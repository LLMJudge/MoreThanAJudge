from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from typing import List, Dict, Optional
import json


ROOT = Path(__file__).resolve().parents[2]
DATA_ROOT = ROOT / "data"
VIEWER_DIR = ROOT / "viewer"


def read_json(path: Path):
    if not path.exists():
        raise HTTPException(status_code=404, detail=f"文件不存在: {path.name}")
    try:
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"读取 {path.name} 失败: {e}")


def get_projects() -> List[Dict[str, str]]:
    """扫描 data/* 作为可选项目，提供展示名称映射。"""
    display_name_map = {
        "app1": "超市管理系统",
    }
    if not DATA_ROOT.exists():
        return []
    items: List[Dict[str, str]] = []
    for p in sorted([d for d in DATA_ROOT.iterdir() if d.is_dir()]):
        # 判定一个目录是否有效项目（含 results 子目录）
        if (p / "results").exists():
            pid = p.name
            items.append({
                "id": pid,
                "name": display_name_map.get(pid, pid)
            })
    return items


def resolve_project_paths(project: Optional[str]):
    pid = project or "app1"
    base = DATA_ROOT / pid
    if not base.exists():
        raise HTTPException(status_code=404, detail=f"未找到项目: {pid}")
    return {
        "project": pid,
        "results": base / "results",
        "temp": base / "temp",
        "settings": base / "settings.json",
    }


app = FastAPI(title="测试报告多维评价 API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


# ===== 文本质量（textual） =====
@app.get("/api/textual/summary")
def textual_summary(project: Optional[str] = None):
    p = resolve_project_paths(project)
    return read_json(p["results"] / "textual_assessment_summary.json")


@app.get("/api/textual/results")
def textual_results(project: Optional[str] = None):
    p = resolve_project_paths(project)
    return read_json(p["results"] / "textual_assessment_result.json")


@app.get("/api/textual/feedback")
def textual_feedback(project: Optional[str] = None):
    p = resolve_project_paths(project)
    return read_json(p["results"] / "textual_feedback_by_tester.json")


# ===== 充分性（adequacy） =====
@app.get("/api/adequacy/summary")
def adequacy_summary(project: Optional[str] = None):
    p = resolve_project_paths(project)
    return read_json(p["results"] / "adequacy_assessment_summary.json")


@app.get("/api/adequacy/results")
def adequacy_results(project: Optional[str] = None):
    p = resolve_project_paths(project)
    return read_json(p["results"] / "adequacy_assessment_result.json")


# ===== 竞争性（competitive） =====
@app.get("/api/competitive/results")
def competitive_results(project: Optional[str] = None):
    p = resolve_project_paths(project)
    return read_json(p["results"] / "competitive_assessment_result.json")


# ===== 树（需求/缺陷聚类树） =====
@app.get("/api/tree")
def tree(project: Optional[str] = None):
    # 兼容两个可能的文件名
    p = resolve_project_paths(project)
    temp = p["temp"]
    # 优先返回需求树
    if (temp / "requirement_tree.json").exists():
        return read_json(temp / "requirement_tree.json")
    if (temp / "defect_cluster_tree.json").exists():
        return read_json(temp / "defect_cluster_tree.json")
    raise HTTPException(status_code=404, detail="未找到树数据: requirement_tree.json 或 defect_cluster_tree.json")


@app.get("/api/requirement/tree")
def requirement_tree(project: Optional[str] = None):
    p = resolve_project_paths(project)
    path = p["temp"] / "requirement_tree.json"
    if path.exists():
        return read_json(path)
    raise HTTPException(status_code=404, detail="未找到需求树数据: requirement_tree.json")


@app.get("/api/defect/tree")
def defect_tree(project: Optional[str] = None):
    p = resolve_project_paths(project)
    path = p["temp"] / "defect_cluster_tree.json"
    if path.exists():
        return read_json(path)
    raise HTTPException(status_code=404, detail="未找到缺陷聚类树数据: defect_cluster_tree.json")


@app.get("/api/projects")
def list_projects():
    return {"projects": get_projects()}


# ===== 项目设置：受控测试人员白名单 =====
@app.get("/api/settings")
def get_settings(project: Optional[str] = None):
    p = resolve_project_paths(project)
    path = p["settings"]
    if not path.exists():
        # 默认：未设置即表示全部可见
        return {"project": p["project"], "allowed_tester_ids": None}
    data = read_json(path)
    allowed = data.get("allowed_tester_ids")
    if allowed is not None:
        allowed = [str(x) for x in allowed]
    return {"project": p["project"], "allowed_tester_ids": allowed}


@app.put("/api/settings")
def put_settings(payload: Dict, project: Optional[str] = None):
    p = resolve_project_paths(project)
    path = p["settings"]
    allowed = payload.get("allowed_tester_ids")
    if allowed is not None and not isinstance(allowed, list):
        raise HTTPException(status_code=400, detail="allowed_tester_ids 应为数组或省略/为 null")
    if allowed is not None:
        allowed = [str(x) for x in allowed]
    path.parent.mkdir(parents=True, exist_ok=True)
    obj = {"allowed_tester_ids": allowed}
    try:
        with path.open("w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, indent=2)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"写入设置失败: {e}")
    return {"project": p["project"], **obj}


# 静态托管 viewer
if VIEWER_DIR.exists():
    app.mount("/", StaticFiles(directory=str(VIEWER_DIR), html=True, check_dir=False), name="viewer")


