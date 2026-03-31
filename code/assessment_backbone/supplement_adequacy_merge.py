#!/usr/bin/env python3
"""
根据原应用的需求树，对增强应用 supplement/testcases 中的新增用例进行映射，
判断其是否补齐原应用中未覆盖的功能点，按测试人员重算覆盖率，并将结果写入增强应用的 results 目录。

用法：
    python supplement_adequacy_merge.py app1 app1_e
"""

import os
import sys
import json
from pathlib import Path
from typing import Dict, List, Tuple, Any

from adequacy_agent import AdequacyAgent
from textual_agent import read_reports_from_excel


def ensure_dir(path: str) -> None:
    Path(path).mkdir(parents=True, exist_ok=True)


def load_requirement_tree_from_original(original_app_base: str) -> Tuple[AdequacyAgent, List[Dict[str, Any]]]:
    """优先从原应用 temp/requirement_tree.json 加载需求树；若不存在则用原应用 test_requirements.txt 重建。

    返回 (adequacy_agent, leaf_nodes)；其中 adequacy_agent.requirement_tree 已填充。
    """
    agent = AdequacyAgent()
    temp_tree_path = os.path.join(original_app_base, "temp", "requirement_tree.json")
    if os.path.exists(temp_tree_path):
        with open(temp_tree_path, 'r', encoding='utf-8') as f:
            agent.requirement_tree = json.load(f)
    else:
        req_file = os.path.join(original_app_base, "test_requirements.txt")
        try:
            with open(req_file, 'r', encoding='utf-8') as f:
                requirements_text = f.read()
        except FileNotFoundError:
            print(f"❌ 未找到需求文档: {req_file}")
            sys.exit(1)
        tree = agent.analyze_requirements_to_tree(requirements_text)
        if not tree:
            print("❌ 构建需求树失败")
            sys.exit(1)
    leaf_nodes = agent.get_leaf_nodes()
    return agent, leaf_nodes


def read_supplement_testcases(supplement_testcases_dir: str) -> Dict[str, List[Dict[str, Any]]]:
    """读取补充测试用例，按 tester_id 分组。文件名需为 <tester_id>.xlsx。"""
    grouped: Dict[str, List[Dict[str, Any]]] = {}
    if not os.path.exists(supplement_testcases_dir):
        print(f"⚠️ 补充测试用例目录不存在: {supplement_testcases_dir}")
        return grouped

    excel_files = [f for f in os.listdir(supplement_testcases_dir) if f.endswith('.xlsx') and f[0].isdigit()]
    for fname in sorted(excel_files, key=lambda x: int(x.split('.')[0])):
        fpath = os.path.join(supplement_testcases_dir, fname)
        try:
            tcs = read_reports_from_excel(fpath, "test_case")
            tester_id = os.path.splitext(fname)[0]
            for tc in tcs:
                tc['source_file'] = fname
                tc['tester_id'] = tester_id
            if tcs:
                grouped.setdefault(tester_id, []).extend(tcs)
            print(f"  读取补充测试用例: {fname} -> {len(tcs)} 条")
        except Exception as e:
            print(f"  读取 {fname} 失败: {e}")
    return grouped


def load_original_adequacy_results(original_results_dir: str) -> Dict[str, Any]:
    path = os.path.join(original_results_dir, "adequacy_assessment_result.json")
    if not os.path.exists(path):
        print(f"⚠️ 原始充分性结果不存在: {path}")
        return {}
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            if isinstance(data, dict):
                return data
            print("⚠️ 原始结果不是字典结构，已忽略")
            return {}
    except Exception as e:
        print(f"⚠️ 读取原始充分性结果失败: {e}")
        return {}


def compute_combined_coverage(
    agent: AdequacyAgent,
    leaf_nodes: List[Dict[str, Any]],
    original_report: Dict[str, Any] | None,
    supplement_testcases: List[Dict[str, Any]] | None,
    tester_id: str
) -> Dict[str, Any]:
    """基于原报告与补充测试用例，计算合并后的覆盖报告。"""
    # 原覆盖集合（路径）
    original_covered_paths = set()
    original_testcase_count = 0
    if isinstance(original_report, Dict):
        details = original_report.get("details", {}) or {}
        for item in details.get("covered_leaf_nodes", []):
            path = item.get("path")
            if path:
                original_covered_paths.add(path)
        original_testcase_count = int(original_report.get("test_cases_count", 0) or 0)

    # 补充覆盖集合（路径）
    supplement_covered_paths = set()
    supplement_testcase_count = 0
    if supplement_testcases:
        mapped = agent.map_test_cases_to_tree(supplement_testcases, agent.requirement_tree)
        eval_report = agent.evaluate_coverage(agent.requirement_tree, mapped)
        details_sup = eval_report.get("details", {}) or {}
        for item in details_sup.get("covered_leaf_nodes", []):
            path = item.get("path")
            if path:
                supplement_covered_paths.add(path)
        supplement_testcase_count = len(supplement_testcases)

    # 合并覆盖
    combined_covered_paths = original_covered_paths | supplement_covered_paths
    leaf_path_to_desc = {n.get("path"): n.get("description") for n in leaf_nodes if n.get("path")}
    total_leaf = len(leaf_path_to_desc)

    covered_list = [{"path": p, "description": leaf_path_to_desc.get(p, "")} for p in sorted(combined_covered_paths)]
    uncovered_list = [
        {"path": p, "description": d}
        for p, d in leaf_path_to_desc.items() if p not in combined_covered_paths
    ]

    covered_count = len(covered_list)
    uncovered_count = total_leaf - covered_count
    coverage_percentage = f"{(covered_count / total_leaf * 100) if total_leaf else 0:.2f}%"

    combined_report = {
        "tester_id": tester_id,
        "test_cases_count": original_testcase_count + supplement_testcase_count,
        "total_atomic_requirements (leaf_nodes)": total_leaf,
        "covered_atomic_requirements": covered_count,
        "uncovered_atomic_requirements": uncovered_count,
        "coverage_percentage": coverage_percentage,
        "details": {
            "covered_leaf_nodes": covered_list,
            "uncovered_leaf_nodes (gaps)": uncovered_list,
            "supplement_newly_covered": [{"path": p, "description": leaf_path_to_desc.get(p, "")} for p in sorted(supplement_covered_paths - original_covered_paths)]
        }
    }
    return combined_report


def main():
    if len(sys.argv) < 3:
        print("用法: python supplement_adequacy_merge.py <original_app> <enhanced_app>")
        print("示例: python supplement_adequacy_merge.py app1 app1_e")
        sys.exit(1)

    original_app = sys.argv[1]
    enhanced_app = sys.argv[2]

    # 路径
    original_base = os.path.join("../data", original_app)
    enhanced_base = os.path.join("../data", enhanced_app)
    supplement_testcases_dir = os.path.join(enhanced_base, "supplement", "testcases")
    original_results_dir = os.path.join(original_base, "results")
    enhanced_results_dir = os.path.join(enhanced_base, "results")
    ensure_dir(enhanced_results_dir)

    # 加载原应用需求树
    print("📖 加载原应用需求树...")
    adequacy_agent, leaf_nodes = load_requirement_tree_from_original(original_base)
    print(f"  叶子节点数: {len(leaf_nodes)}")

    # 加载原充分性结果
    print("📄 读取原应用充分性评估结果...")
    original_results = load_original_adequacy_results(original_results_dir)
    print(f"  原结果测试人员数: {len(original_results)}")

    # 读取补充测试用例
    print("📋 读取补充测试用例...")
    supplement_by_tester = read_supplement_testcases(supplement_testcases_dir)
    print(f"  补充测试人员数: {len(supplement_by_tester)}")

    # 聚合测试人员集合
    all_testers = set(original_results.keys()) | set(supplement_by_tester.keys())

    merged_reports: Dict[str, Any] = {}
    coverage_values: List[float] = []
    for tester_id in sorted(all_testers, key=lambda x: str(x)):
        orig_report = original_results.get(tester_id)
        sup_tcs = supplement_by_tester.get(tester_id)
        combined = compute_combined_coverage(
            adequacy_agent,
            leaf_nodes,
            orig_report,
            sup_tcs,
            tester_id
        )
        merged_reports[tester_id] = combined
        # 记录覆盖数值
        try:
            coverage_values.append(float(combined["coverage_percentage"].replace('%', '')))
        except Exception:
            pass

    # 写入增强应用结果
    out_result_path = os.path.join(enhanced_results_dir, "adequacy_assessment_result.json")
    with open(out_result_path, 'w', encoding='utf-8') as f:
        json.dump(merged_reports, f, ensure_ascii=False, indent=2)

    # 汇总
    summary = {
        "total_testers": len(merged_reports),
        "requirement_tree_stats": {
            "total_nodes": len(adequacy_agent.requirement_tree),
            "leaf_nodes": len(leaf_nodes)
        },
        "coverage_stats": {
            "average_coverage": (sum(coverage_values) / len(coverage_values)) if coverage_values else 0,
            "max_coverage": max(coverage_values) if coverage_values else 0,
            "min_coverage": min(coverage_values) if coverage_values else 0,
            "coverage_distribution": {tid: float(rep["coverage_percentage"].replace('%', '')) for tid, rep in merged_reports.items()}
        }
    }
    out_summary_path = os.path.join(enhanced_results_dir, "adequacy_assessment_summary.json")
    with open(out_summary_path, 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print("\n✅ 合并完成")
    print(f"  覆盖率结果: {out_result_path}")
    print(f"  汇总统计: {out_summary_path}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n⚠️  用户中断")
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        raise


