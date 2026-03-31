const likertLabels = [
  { value: 1, text: "1 非常不同意" },
  { value: 2, text: "2 不同意" },
  { value: 3, text: "3 一般" },
  { value: 4, text: "4 同意" },
  { value: 5, text: "5 非常同意" }
];

const familiarityLabels = [
  { value: 1, text: "1 非常不熟悉" },
  { value: 2, text: "2 不熟悉" },
  { value: 3, text: "3 一般" },
  { value: 4, text: "4 熟悉" },
  { value: 5, text: "5 非常熟悉" }
];

function createScaleRow(question, labels, inputName) {
  const wrapper = document.createElement("div");
  wrapper.className = "scale-row";

  const title = document.createElement("p");
  title.className = "question-title";
  title.textContent = question.label;
  wrapper.appendChild(title);

  const options = document.createElement("div");
  options.className = "scale-options";

  labels.forEach((labelData) => {
    const label = document.createElement("label");
    label.className = "scale-option";

    const input = document.createElement("input");
    input.type = "radio";
    input.name = inputName;
    input.value = String(labelData.value);
    input.required = true;

    const text = document.createElement("span");
    text.textContent = labelData.text;

    label.appendChild(input);
    label.appendChild(text);
    options.appendChild(label);
  });

  wrapper.appendChild(options);
  return wrapper;
}

function createOpenQuestion(question) {
  const wrapper = document.createElement("label");
  wrapper.className = "field";

  const span = document.createElement("span");
  span.textContent = question.label;

  const textarea = document.createElement("textarea");
  textarea.name = question.id;
  textarea.rows = 4;
  textarea.placeholder = "请输入你的回答";

  wrapper.appendChild(span);
  wrapper.appendChild(textarea);
  return wrapper;
}

function validateCurrentStep(stepEl) {
  const requiredElements = Array.from(
    stepEl.querySelectorAll("input[required], textarea[required], select[required]")
  );

  for (const el of requiredElements) {
    if (el.type === "radio") {
      const group = stepEl.querySelectorAll(`input[type="radio"][name="${el.name}"]`);
      const checked = Array.from(group).some((item) => item.checked);
      if (!checked) {
        el.reportValidity();
        return false;
      }
      continue;
    }
    if (!el.checkValidity()) {
      el.reportValidity();
      return false;
    }
  }

  const multiRequiredNames = ["past_task_types", "helpful_parts", "confusing_parts", "transfer_parts", "improve_parts"];
  for (const name of multiRequiredNames) {
    const checkboxes = Array.from(stepEl.querySelectorAll(`input[type="checkbox"][name="${name}"]`));
    if (checkboxes.length > 0 && !checkboxes.some((box) => box.checked)) {
      setStatus("请至少完成当前页面中的多选题。", "error");
      return false;
    }
  }

  return true;
}

let currentStep = 0;
let totalSteps = 0;

function renderStep(stepIndex) {
  const steps = Array.from(document.querySelectorAll(".form-step"));
  totalSteps = steps.length;
  currentStep = stepIndex;

  steps.forEach((step, index) => {
    step.classList.toggle("hidden", index !== stepIndex);
  });

  const stepText = document.getElementById("step-text");
  const progressBar = document.getElementById("step-progress-bar");
  const prevBtn = document.getElementById("prev-btn");
  const nextBtn = document.getElementById("next-btn");
  const submitBtn = document.getElementById("submit-btn");

  stepText.textContent = `第 ${stepIndex + 1} / ${totalSteps} 部分`;
  progressBar.style.width = `${((stepIndex + 1) / totalSteps) * 100}%`;
  prevBtn.classList.toggle("hidden", stepIndex === 0);
  nextBtn.classList.toggle("hidden", stepIndex === totalSteps - 1);
  submitBtn.classList.toggle("hidden", stepIndex !== totalSteps - 1);
  window.scrollTo({ top: 0, behavior: "smooth" });
}

async function initForm() {
  const response = await fetch("/api/schema");
  const schema = await response.json();

  const familiarityContainer = document.getElementById("familiarity-container");
  schema.appFamiliarity.forEach((question) => {
    familiarityContainer.appendChild(createScaleRow(question, familiarityLabels, question.id));
  });

  const likertContainer = document.getElementById("likert-container");
  schema.likertQuestions.forEach((question) => {
    likertContainer.appendChild(createScaleRow(question, likertLabels, question.id));
  });

  const openContainer = document.getElementById("open-container");
  schema.openQuestions.forEach((question) => {
    openContainer.appendChild(createOpenQuestion(question));
  });
}

function serializeForm(form) {
  const formData = new FormData(form);
  const payload = {};
  const multiValueFields = new Set([
    "past_task_types",
    "other_ai_purposes",
    "ai_tools_used",
    "helpful_parts",
    "confusing_parts",
    "transfer_parts",
    "improve_parts"
  ]);

  for (const [key, value] of formData.entries()) {
    if (multiValueFields.has(key)) {
      if (!payload[key]) {
        payload[key] = [];
      }
      payload[key].push(value);
    } else {
      payload[key] = value;
    }
  }

  return payload;
}

function setStatus(message, type = "info") {
  const status = document.getElementById("form-status");
  status.textContent = message;
  status.dataset.type = type;
}

async function handleSubmit(event) {
  event.preventDefault();
  const form = event.currentTarget;
  const submitBtn = document.getElementById("submit-btn");

  if (!form.reportValidity()) {
    setStatus("请先完成所有必答题。", "error");
    return;
  }

  submitBtn.disabled = true;
  setStatus("正在提交，请稍候……");

  try {
    const payload = serializeForm(form);
    const response = await fetch("/api/submit", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(payload)
    });
    const result = await response.json();

    if (!response.ok || !result.ok) {
      const message = result.errors ? result.errors.join("；") : result.message;
      throw new Error(message || "提交失败");
    }

    form.reset();
    window.location.href = "/success.html";
  } catch (error) {
    setStatus(`提交失败：${error.message}`, "error");
  } finally {
    submitBtn.disabled = false;
  }
}

window.addEventListener("DOMContentLoaded", async () => {
  try {
    await initForm();
    const form = document.getElementById("survey-form");
    document.getElementById("survey-form").addEventListener("submit", handleSubmit);
    document.getElementById("prev-btn").addEventListener("click", () => {
      renderStep(Math.max(0, currentStep - 1));
    });
    document.getElementById("next-btn").addEventListener("click", () => {
      const steps = Array.from(document.querySelectorAll(".form-step"));
      if (!validateCurrentStep(steps[currentStep])) {
        return;
      }
      setStatus("");
      renderStep(Math.min(steps.length - 1, currentStep + 1));
    });
    renderStep(0);
  } catch (error) {
    setStatus(`问卷加载失败：${error.message}`, "error");
  }
});
