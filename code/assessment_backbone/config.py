# API配置文件
# 请替换下面的API密钥为实际的密钥

# DeepSeek API配置
DEEPSEEK_API_KEY = "sk-xxxxxxxxxxx"
DEEPSEEK_BASE_URL = "https://api.deepseek.com/v1"

# Kimi API配置
KIMI_API_KEY = "sk-xxxxxxxxxxx"
KIMI_BASE_URL = "https://api.moonshot.cn/v1"

# OpenAI API配置
OPENAI_API_KEY = "sk-xxxxxxxxxxx"
OPENAI_BASE_URL = "https://api.openai.com/v1"  # 使用转发GPT的URL

# 模型配置
DEEPSEEK_MODEL = "deepseek-chat"
KIMI_MODEL = "kimi-k2-0711-preview"
GPT4O_MODEL = "gpt-4o-2024-05-13"

# 通用参数配置
TEMPERATURE = 0.1
TOP_P = 0.9

# 并发配置
MAX_WORKERS = 2  # 双LLM并发数量
TEXTUAL_EVAL_POOL_SIZE = 5  # 文本评估线程池大小（按报告并发）
ADEQUACY_MAPPING_POOL_SIZE = 10  # 充分性映射线程池大小（同一测试人员用例并发）

# 评估模式配置
ENABLE_DUAL_LLM_ASSESSMENT = True  # 是否开启双LLM评估
ENABLE_ARBITRATION = True  # 是否开启仲裁功能（当有分歧时使用GPT-4o解决）
DEFAULT_SINGLE_LLM = "kimi"  # 单LLM模式下使用的默认LLM: "deepseek" 或 "kimi"

# 文本性评估配置
ENABLE_TEXTUAL_SAMPLING = True  # 是否开启抽样评估
TEXTUAL_SAMPLE_SIZE = 5  # 抽样评估时每个类型的样本数量
TEXTUAL_SAMPLE_TESTCASE_SIZE = 5  # 抽样评估时测试用例的样本数量
TEXTUAL_SAMPLE_DEFECT_SIZE = 5  # 抽样评估时缺陷的样本数量
ENABLE_TEXTUAL_RESUME = True  # 断点续评：开启后将跳过已存在结果的测试人员

# 文本反馈配置（基于评估结果给出可操作的改进建议）
ENABLE_TEXTUAL_FEEDBACK = True  # 是否在评估后生成面向测试者的文本质量反馈
TEXTUAL_FEEDBACK_MODEL = GPT4O_MODEL  # 生成反馈所用模型，默认与仲裁相同

# 充分性覆盖反馈配置
ENABLE_ADEQUACY_FEEDBACK = True  # 是否在充分性评估后为每位测试人员生成覆盖反馈
ADEQUACY_FEEDBACK_MODEL = GPT4O_MODEL

# 竞争性评估反馈配置
ENABLE_COMPETITIVE_FEEDBACK = True  # 是否在竞争性评估后为每位测试人员生成反馈
COMPETITIVE_FEEDBACK_MODEL = GPT4O_MODEL

# 输出配置
SAVE_DETAILED_RESULTS = True
OUTPUT_FILE_PREFIX = "textual_evaluation_results"

# 提示词日志配置
ENABLE_PROMPT_LOGGING = False
# 相对运行目录的日志路径，运行时会自动创建
PROMPT_LOG_DIR = "logs/textual_prompts"
# 是否合并写入单个日志文件；False 时按报告拆分独立文件
PROMPT_LOG_COMBINE = False

# --- 定量指标清单定义 ---
CHECKLIST_TEMPLATE = {
  "Morphological": [
    {
      "id": "RM1",
      "name": "Text Length",
      "rule_code": "RM1",
      "rule_content": "Text length is within the preset range.",
      "score": 3,
      "checkpoints": [
        { "description": "用例/缺陷描述及复现步骤的文本长度之和应在20字以上。", "value": False },
        { "description": "整体文本长度应该在100字以内。", "value": False },
        { "description": "文本只描述了一个测试用例/缺陷，符合原子性。", "value": False }
      ]
    },
    {
      "id": "RM2", 
      "name": "Readability",
      "rule_code": "RM2",
      "rule_content": "The description is concise, fluent, and easy to understand.",
      "score": 2,
      "checkpoints": [
        { "description": "描述是否简洁明了，没有冗余信息。", "value": False },
        { "description": "描述是否流畅且易于理解，没有歧义。", "value": False }
      ]
    },
    {
      "id": "RM3",
      "name": "Punctuation", 
      "rule_code": "RM3",
      "rule_content": "Punctuation is used correctly.",
      "score": 3,
      "checkpoints": [
        { "description": "所有句子是否使用正确的标点符号结尾。", "value": False },
        { "description": "逗号和其他内部标点符号使用得当，无标点符号过多影响可读性的问题。", "value": False },
        { "description": "没有中英文逗号混用的情况。", "value": False }
      ]
    }
  ],
  "Relational": [
    {
      "id": "RR1",
      "name": "Itemization",
      "rule_code": "RR1", 
      "rule_content": "Operational steps are listed with numbered annotations.",
      "score": 5,
      "checkpoints": [
        { "description": "是否使用指示符号分点描述操作步骤。", "value": False },
        { "description": "是否使用一些数字符号或‘-、*、•’等符号来分点。", "value": False },
        { "description": "编号注释是否一致且正确，不存在分点符号混用的情况。", "value": False },
        { "description": "数字分点应按顺序递增，不存在跳点的情况。", "value": False },
        { "description": "每个步骤是否包含明确且独立的动作。", "value": False }
      ]
    },
    {
      "id": "RR2",
      "name": "Environment",
      "rule_code": "RR2",
      "rule_content": "Environmental information is present and detailed.",
      "score": 3,
      "checkpoints": [
        { "description": "环境信息是否已提供。", "value": False },
        { "description": "是否包含硬件信息（计算机配置或手机型号）。", "value": False },
        { "description": "是否包含软件信息（操作系统及浏览器版本）。", "value": False }
      ]
    },
    {
      "id": "RR3",
      "name": "Preconditions",
      "rule_code": "RR3",
      "rule_content": "Preconditions are described and complete.",
      "score": 2,
      "checkpoints": [
        { "description": "前置条件是否已描述。", "value": False },
        { "description": "前置条件是否完整且足以支持测试执行。", "value": False }
      ]
    },
    {
      "id": "RR4",
      "name": "Expected Results",
      "rule_code": "RR4",
      "rule_content": "Expected results are filled in standardly.",
      "score": 2,
      "checkpoints": [
        { "description": "预期结果是否已填写。", "value": False },
        { "description": "预期结果的描述是否规范且清晰。", "value": False }
      ]
    },
    {
      "id": "RR5",
      "name": "Additional Information",
      "rule_code": "RR5",
      "rule_content": "All other fields except for the above information are filled in.",
      "score": 2,
      "checkpoints": [
        { "description": "除上述信息外，所有其他必填字段是否都已填写。", "value": False },
        { "description": "所提供的补充信息是否相关且完整。", "value": False }
      ]
    },
    {
      "id": "RR6",
      "name": "Screenshot",
      "rule_code": "RR6(*)",
      "rule_content": "For defects, there should be screenshots for explanation.",
      "score": 3,
      "is_defect_specific": True,
      "checkpoints": [
        { "description": "针对缺陷，是否提供了截图。", "value": False },
        { "description": "截图的命名是否按照缺陷编号命名，能够快速从缺陷定位到截图。", "value": False },
        { "description": "截图命名清晰且具备可读性。", "value": False }
      ]
    }
  ],
  "Analytical": [
    {
      "id": "RA1",
      "name": "User Interface",
      "rule_code": "RA1",
      "rule_content": "There is a clear enough description of the interface elements.",
      "score": 5,
      "checkpoints": [
        { "description": "句子中是否明确提到了页面（如登录页面）或页面元素（如XX按钮、XX输入框）等相关词汇。", "value": False },
        { "description": "对界面元素的描述是否清晰且无歧义（如点击‘登录’按钮而不是点击按钮）。", "value": False },
        { "description": "描述是否足够具体，能够帮助审核人员快速定位到页面上的相应元素（如点击菜单栏上xx栏目）。", "value": False },
        { "description": "复现步骤的每条描述都包含界面元素的描述。", "value": False },
        { "description": "界面元素的描述是否有效帮助理解并执行复现步骤。", "value": False }
      ]
    },
    {
      "id": "RA2",
      "name": "User Behavior",
      "rule_code": "RA2",
      "rule_content": "There is a clear enough description of the interface elements.",
      "score": 5,
      "checkpoints": [
        { "description": "交互行为是否已描述（如点击、输入、选择、滚动等）。", "value": False },
        { "description": "每个交互行为是否都绑定到界面元素。", "value": False },
        { "description": "交互行为的顺序是否符合逻辑，前后连贯。", "value": False },
        { "description": "交互过程中任何特定输入数据是否已描述。", "value": False },
        { "description": "所描述的交互行为是否准确反映了测试场景。", "value": False }
      ]
    },
    {
      "id": "RA3",
      "name": "Defect Feedback",
      "rule_code": "RA3(*)",
      "rule_content": "For defects, defect feedback should be included.",
      "score": 3,
      "is_defect_specific": True,
      "checkpoints": [
        { "description": "针对缺陷，是否包含了缺陷反馈（如XX导致了XX问题）。", "value": False },
        { "description": "缺陷反馈是否清晰地描述了Bug的细节（而不是笼统的描述，如系统异常）。", "value": False },
        { "description": "缺陷反馈是否包含了重现/理解所需的详细信息。", "value": False }
      ]
    }
  ]
}

# --- Excel文件列名映射 ---
EXCEL_COL_MAPPING_TESTCASE = {
    "用例编号": "test_case_id",
    "用例名称": "title",
    "优先级": "priority",
    "用例描述": "description",
    "前置条件": "preconditions",
    "环境配置": "environmental_info",
    "操作步骤": "steps_to_reproduce",
    "输入数据": "input_data",
    "预期结果": "expected_result",
    "评判标准": "judgment_criteria",
    "其他说明": "additional_notes",
    "设计人员": "designer",
    "实际结果": "test_result", 
    "测试结论": "test_conclusion", 
    "附件": "attachments" 
}

EXCEL_COL_MAPPING_DEFECT = {
    "缺陷编号": "defect_id",
    "对应用例编号": "test_case_id_ref",
    "缺陷描述": "description",
    "缺陷类型": "defect_type",
    "前置条件": "preconditions",
    # "缺陷界面标题": "ui_title",
    "操作步骤": "steps_to_reproduce",
    "环境信息": "environmental_info",
    "输入数据": "input_data",
    "预期结果": "expected_result",
    "实际结果": "actual_result",
    "报告填写时间": "report_fill_time",
    "提交人员": "submitter",
    "缺陷界面截图": "attachments_screenshot",
    # "缺陷录屏": "attachments_video"
}

# --- 系统提示词配置已移至prompts.py ---
# 为保持向后兼容性，这里从prompts.py导入提示词
from prompts import SYSTEM_PROMPT_EVALUATOR, SYSTEM_PROMPT_ARBITRATOR

# --- 数据路径配置 ---
DEFAULT_DATA_DIR = "data"
DEFAULT_TESTCASE_SUBDIR = "testcases"
DEFAULT_DEFECT_SUBDIR = "defects" 