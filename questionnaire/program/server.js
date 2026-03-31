const http = require("http");
const fs = require("fs");
const path = require("path");
const { URL } = require("url");

const PORT = process.env.PORT || 3000;
const HOST = process.env.HOST || "0.0.0.0";

const ROOT = __dirname;
const PUBLIC_DIR = path.join(ROOT, "public");
const DATA_DIR = path.join(ROOT, "data");
const JSONL_FILE = path.join(DATA_DIR, "responses.jsonl");
const CSV_FILE = path.join(DATA_DIR, "responses.csv");

fs.mkdirSync(DATA_DIR, { recursive: true });

const SURVEY_SCHEMA = {
  likertQuestions: [
    { id: "q1", label: "我能够清楚理解系统给出的反馈内容。" },
    { id: "q2", label: "系统指出的问题通常与我报告中的真实问题一致。" },
    { id: "q3", label: "系统给出的建议具体、明确、容易执行。" },
    { id: "q4", label: "系统反馈帮助我发现了此前未注意到的报告缺陷。" },
    { id: "q5", label: "我总体上信任系统反馈的质量。" },
    { id: "q6", label: "我根据系统反馈修改了测试报告的表达、结构或细节。" },
    { id: "q7", label: "我根据系统反馈补充了遗漏的测试点或需求覆盖。" },
    { id: "q8", label: "系统反馈改变了我撰写测试用例或缺陷报告的习惯。" },
    { id: "q9", label: "在后续新任务中，我会主动应用此前反馈中学到的方法。" },
    { id: "q10", label: "系统反馈帮助我更系统地思考需求覆盖。" },
    { id: "q11", label: "系统反馈对后续任务仍然有帮助，而不仅限于当前任务。" },
    { id: "q12", label: "如果未来继续进行众包测试，我愿意再次使用这种反馈机制。" },
    { id: "q13", label: "有时我觉得系统反馈更像是在要求我迎合评分标准，而不是真正提升报告质量。" },
    { id: "q14", label: "有时系统反馈会让我感到困惑，不知道该如何修改。" }
  ],
  appFamiliarity: [
    { id: "familiar_management", label: "你对超市/管理系统类应用的熟悉程度" },
    { id: "familiar_ecommerce", label: "你对电商类系统的熟悉程度" },
    { id: "familiar_utility", label: "你对待办/效率工具类 App 的熟悉程度" }
  ],
  openQuestions: []
};

const SECTION_DEFINITIONS = [
  {
    title: "二、背景信息",
    fields: [
      "crowd_testing_duration",
      "has_testcase_experience",
      "has_bugreport_experience",
      "past_task_types",
      "past_task_types_other"
    ]
  },
  {
    title: "三、软件测试课程或训练背景",
    fields: [
      "learned_testing_courses",
      "trained_testcase_design",
      "trained_bugreport_writing",
      "req_based_testing_familiarity"
    ]
  },
  {
    title: "四、软件开发/编程背景",
    fields: [
      "has_programming_experience",
      "programming_experience_duration",
      "joined_software_projects",
      "web_android_experience"
    ]
  },
  {
    title: "五、AI 工具使用情况",
    fields: [
      "daily_ai_usage",
      "other_ai_usage",
      "other_ai_purposes",
      "other_ai_purposes_other",
      "other_ai_impact",
      "ai_tools_used"
    ]
  },
  {
    title: "六、对自动反馈的先验经验",
    fields: [
      "used_auto_feedback_before",
      "used_review_comments_before",
      "used_ai_revision_suggestions_before"
    ]
  },
  {
    title: "七、任务投入程度",
    fields: [
      "task_engagement_level",
      "read_requirements_carefully",
      "read_feedback_carefully",
      "revision_scope"
    ]
  },
  {
    title: "八、需求文档使用习惯与系统熟悉度",
    fields: [
      "design_based_on_requirements",
      "split_requirements_into_points",
      "focus_on_coverage_completeness",
      "familiar_management",
      "familiar_ecommerce",
      "familiar_utility"
    ]
  },
  {
    title: "九、报告写作自评与对系统反馈的看法",
    fields: [
      "self_eval_testcase_writing",
      "self_eval_bugreport_writing",
      "self_eval_requirement_coverage",
      ...SURVEY_SCHEMA.likertQuestions.map((item) => item.id)
    ]
  },
  {
    title: "十、补充问题",
    fields: [
      "helpful_parts",
      "helpful_parts_other",
      "confusing_parts",
      "confusing_parts_other",
      "transfer_parts",
      "transfer_parts_other",
      "improve_parts",
      "improve_parts_other"
    ]
  }
];

const CSV_HEADERS = ["submitted_at"].concat(
  SECTION_DEFINITIONS.reduce((fields, section) => fields.concat(section.fields), [])
);

function ensureCsvHeader() {
  if (fs.existsSync(CSV_FILE)) {
    return;
  }
  fs.writeFileSync(CSV_FILE, `${CSV_HEADERS.join(",")}\n`, "utf8");
}

function sendJson(res, statusCode, payload) {
  res.writeHead(statusCode, {
    "Content-Type": "application/json; charset=utf-8",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Methods": "GET,POST,OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type"
  });
  res.end(JSON.stringify(payload));
}

function sendFile(res, filePath) {
  const ext = path.extname(filePath).toLowerCase();
  const contentTypeMap = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".json": "application/json; charset=utf-8"
  };
  const contentType = contentTypeMap[ext] || "application/octet-stream";
  fs.readFile(filePath, (err, data) => {
    if (err) {
      res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
      res.end("Not found");
      return;
    }
    res.writeHead(200, { "Content-Type": contentType });
    res.end(data);
  });
}

function sanitizeText(value) {
  if (value === undefined || value === null) {
    return "";
  }
  return String(value).replace(/\r?\n/g, " ").trim();
}

function sanitizeMulti(value) {
  if (!Array.isArray(value)) {
    return "";
  }
  return value.map((item) => sanitizeText(item)).filter(Boolean).join("; ");
}

function csvEscape(value) {
  const text = sanitizeText(value);
  if (text.includes(",") || text.includes('"')) {
    return `"${text.replace(/"/g, '""')}"`;
  }
  return text;
}

function readRequestBody(req) {
  return new Promise((resolve, reject) => {
    let raw = "";
    req.on("data", (chunk) => {
      raw += chunk;
      if (raw.length > 2 * 1024 * 1024) {
        reject(new Error("payload too large"));
        req.destroy();
      }
    });
    req.on("end", () => resolve(raw));
    req.on("error", reject);
  });
}

function getTimestamp() {
  const date = new Date();
  const iso = new Date(date.getTime() + 8 * 60 * 60 * 1000).toISOString();
  return iso.replace(".000Z", "+08:00");
}

function validatePayload(payload) {
  const errors = [];
  const requiredText = [
    "crowd_testing_duration",
    "has_testcase_experience",
    "has_bugreport_experience",
    "learned_testing_courses",
    "trained_testcase_design",
    "trained_bugreport_writing",
    "req_based_testing_familiarity",
    "has_programming_experience",
    "programming_experience_duration",
    "joined_software_projects",
    "web_android_experience",
    "daily_ai_usage",
    "other_ai_usage",
    "other_ai_impact",
    "used_auto_feedback_before",
    "used_review_comments_before",
    "used_ai_revision_suggestions_before",
    "task_engagement_level",
    "read_requirements_carefully",
    "read_feedback_carefully",
    "revision_scope",
    "design_based_on_requirements",
    "split_requirements_into_points",
    "focus_on_coverage_completeness",
    "self_eval_testcase_writing",
    "self_eval_bugreport_writing",
    "self_eval_requirement_coverage",
    "familiar_management",
    "familiar_ecommerce",
    "familiar_utility",
    ...SURVEY_SCHEMA.likertQuestions.map((item) => item.id)
  ];

  requiredText.forEach((field) => {
    if (!sanitizeText(payload[field])) {
      errors.push(`Missing required field: ${field}`);
    }
  });

  ["past_task_types", "helpful_parts", "confusing_parts", "transfer_parts", "improve_parts"].forEach((field) => {
    if (!Array.isArray(payload[field]) || payload[field].length === 0) {
      errors.push(`Missing required multi-select field: ${field}`);
    }
  });

  return errors;
}

function normalizePayload(payload) {
  return {
    submitted_at: getTimestamp(),
    crowd_testing_duration: sanitizeText(payload.crowd_testing_duration),
    has_testcase_experience: sanitizeText(payload.has_testcase_experience),
    has_bugreport_experience: sanitizeText(payload.has_bugreport_experience),
    past_task_types: sanitizeMulti(payload.past_task_types),
    past_task_types_other: sanitizeText(payload.past_task_types_other),
    learned_testing_courses: sanitizeText(payload.learned_testing_courses),
    trained_testcase_design: sanitizeText(payload.trained_testcase_design),
    trained_bugreport_writing: sanitizeText(payload.trained_bugreport_writing),
    req_based_testing_familiarity: sanitizeText(payload.req_based_testing_familiarity),
    has_programming_experience: sanitizeText(payload.has_programming_experience),
    programming_experience_duration: sanitizeText(payload.programming_experience_duration),
    joined_software_projects: sanitizeText(payload.joined_software_projects),
    web_android_experience: sanitizeText(payload.web_android_experience),
    daily_ai_usage: sanitizeText(payload.daily_ai_usage),
    other_ai_usage: sanitizeText(payload.other_ai_usage),
    other_ai_purposes: sanitizeMulti(payload.other_ai_purposes),
    other_ai_purposes_other: sanitizeText(payload.other_ai_purposes_other),
    other_ai_impact: sanitizeText(payload.other_ai_impact),
    ai_tools_used: sanitizeMulti(payload.ai_tools_used),
    used_auto_feedback_before: sanitizeText(payload.used_auto_feedback_before),
    used_review_comments_before: sanitizeText(payload.used_review_comments_before),
    used_ai_revision_suggestions_before: sanitizeText(payload.used_ai_revision_suggestions_before),
    task_engagement_level: sanitizeText(payload.task_engagement_level),
    read_requirements_carefully: sanitizeText(payload.read_requirements_carefully),
    read_feedback_carefully: sanitizeText(payload.read_feedback_carefully),
    revision_scope: sanitizeText(payload.revision_scope),
    design_based_on_requirements: sanitizeText(payload.design_based_on_requirements),
    split_requirements_into_points: sanitizeText(payload.split_requirements_into_points),
    focus_on_coverage_completeness: sanitizeText(payload.focus_on_coverage_completeness),
    familiar_management: sanitizeText(payload.familiar_management),
    familiar_ecommerce: sanitizeText(payload.familiar_ecommerce),
    familiar_utility: sanitizeText(payload.familiar_utility),
    self_eval_testcase_writing: sanitizeText(payload.self_eval_testcase_writing),
    self_eval_bugreport_writing: sanitizeText(payload.self_eval_bugreport_writing),
    self_eval_requirement_coverage: sanitizeText(payload.self_eval_requirement_coverage),
    q1: sanitizeText(payload.q1),
    q2: sanitizeText(payload.q2),
    q3: sanitizeText(payload.q3),
    q4: sanitizeText(payload.q4),
    q5: sanitizeText(payload.q5),
    q6: sanitizeText(payload.q6),
    q7: sanitizeText(payload.q7),
    q8: sanitizeText(payload.q8),
    q9: sanitizeText(payload.q9),
    q10: sanitizeText(payload.q10),
    q11: sanitizeText(payload.q11),
    q12: sanitizeText(payload.q12),
    q13: sanitizeText(payload.q13),
    q14: sanitizeText(payload.q14),
    helpful_parts: sanitizeMulti(payload.helpful_parts),
    helpful_parts_other: sanitizeText(payload.helpful_parts_other),
    confusing_parts: sanitizeMulti(payload.confusing_parts),
    confusing_parts_other: sanitizeText(payload.confusing_parts_other),
    transfer_parts: sanitizeMulti(payload.transfer_parts),
    transfer_parts_other: sanitizeText(payload.transfer_parts_other),
    improve_parts: sanitizeMulti(payload.improve_parts),
    improve_parts_other: sanitizeText(payload.improve_parts_other)
  };
}

function appendResponse(record) {
  fs.appendFileSync(JSONL_FILE, `${JSON.stringify(record, null, 0)}\n`, "utf8");
  const row = CSV_HEADERS.map((field) => csvEscape(record[field] || "")).join(",");
  fs.appendFileSync(CSV_FILE, `${row}\n`, "utf8");
}

ensureCsvHeader();

const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, `http://${req.headers.host || "localhost"}`);

  if (req.method === "OPTIONS") {
    sendJson(res, 204, {});
    return;
  }

  if (req.method === "GET" && url.pathname === "/api/schema") {
    sendJson(res, 200, SURVEY_SCHEMA);
    return;
  }

  if (req.method === "POST" && url.pathname === "/api/submit") {
    try {
      const raw = await readRequestBody(req);
      const payload = JSON.parse(raw || "{}");
      const errors = validatePayload(payload);
      if (errors.length > 0) {
        sendJson(res, 400, { ok: false, errors });
        return;
      }
      const record = normalizePayload(payload);
      appendResponse(record);
      sendJson(res, 200, { ok: true });
    } catch (error) {
      sendJson(res, 500, { ok: false, message: error.message || "submit failed" });
    }
    return;
  }

  if (req.method === "GET" && url.pathname === "/health") {
    sendJson(res, 200, { status: "ok" });
    return;
  }

  const safePath = url.pathname === "/" ? "/index.html" : url.pathname;
  const filePath = path.join(PUBLIC_DIR, safePath);
  if (!filePath.startsWith(PUBLIC_DIR)) {
    sendJson(res, 403, { ok: false, message: "forbidden" });
    return;
  }
  sendFile(res, filePath);
});

server.listen(PORT, HOST, () => {
  console.log(`Questionnaire app listening at http://${HOST}:${PORT}`);
});
