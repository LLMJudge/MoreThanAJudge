# 命令使用说明

## 命令格式

```bash
python main.py <app_name> [tester_id] [dimension]
```

## 参数说明

| 参数 | 必需 | 说明 | 示例 |
|-----|------|------|------|
| app_name | ✅ | 应用名称 | app1, app2, app3 |
| tester_id | ❌ | 测试人员ID | 18, 19, 20 |
| dimension | ❌ | 评估维度 | adequacy, textual, textual-testcase 等 |

## 维度选项

| 维度 | 说明 | 评估内容 |
|------|------|---------|
| all（默认） | 全部维度 | 充分性 + 文本质量 + 竞争性 |
| adequacy | 充分性评估 | 测试用例对需求的覆盖率 |
| textual | 文本质量评估 | 测试用例和缺陷的文本质量 |
| textual-testcase | 文本质量（仅测试用例） | 只评估测试用例 |
| textual-defect | 文本质量（仅缺陷） | 只评估缺陷报告 |
| competitive | 竞争性评估 | 缺陷的独特性和价值 |

## 常用命令

### 全量评估
```bash
# 评估所有测试人员的所有维度
python main.py app1
```

### 单测试人员评估
```bash
# 评估18号测试人员的所有维度
python main.py app1 18

# 只评估18号的充分性
python main.py app1 18 adequacy

# 只评估18号的文本质量（完整）
python main.py app1 18 textual

# 只评估18号的测试用例文本质量
python main.py app1 18 textual-testcase

# 只评估18号的缺陷文本质量
python main.py app1 18 textual-defect

# 只评估18号的竞争性
python main.py app1 18 competitive
```

## 典型场景

### 场景1：修改了测试用例
```bash
# 1. 修改文件
vim ../data/app1/testcases/18.xlsx

# 2. 重新评估（推荐只评估相关维度）
python main.py app1 18 textual-testcase  # 评估测试用例文本质量
python main.py app1 18 adequacy           # 评估覆盖率
```

### 场景2：修改了缺陷报告
```bash
# 1. 修改文件
vim ../data/app1/defects/18.xlsx

# 2. 重新评估
python main.py app1 18 textual-defect    # 评估缺陷文本质量
python main.py app1 18 competitive        # 评估竞争性
```

### 场景3：需求文档变更
```bash
# 1. 删除需求树缓存，强制重建
rm ../data/app1/temp/requirement_tree.json

# 2. 重新评估充分性
python main.py app1 18 adequacy
```

## 核心特性

### 1. 智能缓存
- 自动复用 `temp/requirement_tree.json`（需求树）
- 自动复用 `temp/defect_cluster_tree.json`（缺陷聚类树）
- 大幅提升评估速度

### 2. 结果合并
- 读取现有评估结果
- 只更新指定测试人员的数据
- 保留其他测试人员的结果不变

### 3. 选择性评估
- 可以只评估特定维度
- 可以只评估测试用例或缺陷
- 灵活控制评估范围

## 文件位置

### 输入文件
- 测试用例：`data/app1/testcases/<tester_id>.xlsx`
- 缺陷报告：`data/app1/defects/<tester_id>.xlsx`
- 需求文档：`data/app1/test_requirements.txt`

### 缓存文件
- 需求树：`data/app1/temp/requirement_tree.json`
- 缺陷树：`data/app1/temp/defect_cluster_tree.json`

### 输出文件
- 充分性结果：`data/app1/results/adequacy_assessment_result.json`
- 文本质量结果：`data/app1/results/textual_assessment_result.json`
- 竞争性结果：`data/app1/results/competitive_assessment_result.json`

## 注意事项

1. **部分评估的影响**：只评估测试用例或缺陷时，未评估部分的分数为0
2. **缓存管理**：需求文档变更后，需删除 `requirement_tree.json` 重新构建
3. **结果备份**：重要评估前建议备份 `results/` 目录

## 查看帮助

```bash
# 显示所有可用的维度选项
python main.py app1 18 help
```

## 测试工具

```bash
# 检查数据准备情况
python test_single_tester.py app1 18
```

