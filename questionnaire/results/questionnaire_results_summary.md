# Questionnaire Results Summary

## Overview

This directory contains the public questionnaire results associated with the paper *More than a Judge: An Empirical Study of Agent-Human Interaction in Crowdsourced Testing Assessment*.

The questionnaire was administered after the four-stage human-subject study. A total of 17 of the 20 study participants returned valid questionnaires, corresponding to an 85.0% response rate.

## Public Artifact Note

The public results package has been sanitized for artifact sharing.

- Personal identifiers have been removed.
- Submission IP addresses have been removed.
- Submission timestamps have been removed.
- The background item asking how many crowdsourced testing tasks a respondent had completed has been removed from the public data package.
- Respondents are represented only by anonymous IDs (`R01`-`R17`).

The main public data file is:

- `questionnaire_responses_public.csv`

## 1. Data Quality and Sample Coverage

- Full human-subject study sample: 20 testers
- Returned questionnaires: 17
- Public questionnaire sample used here: 17 valid responses
- Response rate: 85.0%

The questionnaire evidence is complementary rather than standalone. In the paper, it is used to complement the artifact-based report-quality analyses rather than replace them.

## 2. Respondent Profile Highlights

### Crowdsourced testing background

- Less than 3 months: 5/17 (29.4%)
- 3-6 months: 10/17 (58.8%)
- 6-12 months: 1/17 (5.9%)
- More than 1 year: 1/17 (5.9%)

### Training and prior testing-related preparation

- Formal software-testing coursework: 17/17 (100.0%)
- Systematic testcase-design training with exercises: 10/17 (58.8%)
- Systematic testcase-design training applied in multiple tasks: 7/17 (41.2%)
- Systematic defect-report training with exercises: 11/17 (64.7%)
- Systematic defect-report training applied in multiple tasks: 5/17 (29.4%)

### Requirement-oriented testing habits

- Familiar with requirement-based test design at level 4-5: 15/17 (88.2%)
- Mainly design tests based on requirement documents at level 4-5: 13/17 (76.5%)
- Usually decompose requirements into functional points at level 4-5: 15/17 (88.2%)
- Explicitly pay attention to coverage completeness at level 4-5: 14/17 (82.4%)

### Programming and system-experience background

- Programming experience: 16/17 (94.1%)
- Prior software-project participation: 5/17 (29.4%)
- Mainly Web/Android usage experience: 11/17 (64.7%)
- Both usage and development experience: 3/17 (17.6%)

Overall, the respondent subset is best characterized as a trained but heterogeneous crowd-testing cohort rather than as complete novices or professional software testers.

## 3. Other AI Tool Usage During the Study Tasks

### Whether respondents used other AI tools

- No other AI use: 1/17 (5.9%)
- Occasional use for a few parts: 13/17 (76.5%)
- Frequent use across the four stages: 3/17 (17.6%)

### What the other AI tools were mainly used for

Among the 16 respondents who reported using other AI tools:

- Organizing testing ideas: 9/16 (56.2%)
- Understanding system functionality or page flows: 8/16 (50.0%)
- Understanding requirements: 7/16 (43.8%)
- Polishing testcase/report wording: 7/16 (43.8%)
- Supplementing steps or expected results: 6/16 (37.5%)
- Generating test points: 5/16 (31.2%)
- Helping write or refine defect reports: 3/16 (18.8%)

### Which AI tools were used

Among the 16 respondents classified as users of other AI tools:

- DeepSeek: 16/16 (100.0%)
- Kimi: 9/16 (56.2%)
- Doubao: 9/16 (56.2%)
- ChatGPT: 5/16 (31.2%)
- Qwen: 5/16 (31.2%)
- Gemini: 2/16 (12.5%)
- Claude: 1/16 (6.2%)
- Zhipu GLM: 1/16 (6.2%)

This pattern suggests that external AI assistance was common but usually partial rather than dominant.

## 4. Feedback Perception, Adoption, and Transfer

For the Likert items below, `Agree` corresponds to ratings 4-5.

| Item | Mean | Agree |
|---|---:|---:|
| Understand feedback | 3.65 | 64.7% |
| Feedback matches real problems | 3.71 | 64.7% |
| Feedback is specific and actionable | 3.65 | 70.6% |
| Helped notice previously missed problems | 3.94 | 76.5% |
| Trust feedback quality | 3.71 | 52.9% |
| Revised wording/structure/details based on feedback | 3.94 | 82.4% |
| Added missing test points or coverage | 3.94 | 76.5% |
| Changed report-writing habits | 3.71 | 70.6% |
| Would proactively apply learned methods later | 3.82 | 82.4% |
| Helped think more systematically about coverage | 3.76 | 76.5% |
| Help remains useful beyond the current task | 3.88 | 82.4% |
| Would reuse this feedback mechanism in future | 3.71 | 64.7% |
| Feels like gaming the scoring standard | 3.12 | 29.4% |
| Feels confused about how to revise | 3.47 | 41.2% |

The pattern is broadly consistent with the manuscript's interpretation:

- respondents generally understood the feedback,
- many acted on it in revision,
- many reported carrying some of the learned practices into later tasks,
- but some friction remained around specificity, grounding, and execution.

## 5. Semi-open Selection Themes

The optional free-text boxes were largely blank, so the main qualitative signal comes from the selected semi-open options.

### What was most helpful?

- Reminding testers of omitted requirement/function points: 15/17 (88.2%)
- Improving defect reproduction descriptions: 11/17 (64.7%)
- Helping supplement steps or expected results: 11/17 (64.7%)
- Pointing out unclear report expressions: 11/17 (64.7%)
- Helping check coverage more systematically: 10/17 (58.8%)

### What was most confusing or difficult to execute?

- Some feedback conflicted with the tester's own understanding: 11/17 (64.7%)
- Some coverage reminders were hard to operationalize into concrete test points: 10/17 (58.8%)
- Some suggestions were too generic: 9/17 (52.9%)
- Some revisions felt labor-intensive: 6/17 (35.3%)

### What practices were carried into later tasks?

- Paying more attention to whether test steps are clear and complete: 13/17 (76.5%)
- Paying more attention to checking coverage against requirement documents: 13/17 (76.5%)
- Paying more attention to whether expected results are explicit: 11/17 (64.7%)
- Paying more attention to whether defect reproduction information is sufficient: 10/17 (58.8%)

### What improvements were most desired?

- More specific feedback: 11/17 (64.7%)
- More accurate feedback: 11/17 (64.7%)
- Feedback more closely grounded in realistic testing-task scenarios: 10/17 (58.8%)
- Better distinction between severe and ordinary issues: 8/17 (47.1%)

## 6. Included Figure Files

The `figures/` subdirectory contains the public PDF figures prepared from the questionnaire analysis:

- `questionnaire_ai_usage.pdf`
- `questionnaire_feedback_perception.pdf`
- `questionnaire_feedback_perception_split.pdf`
- `questionnaire_semi_open_themes.pdf`

These figures visualize the same questionnaire constructs discussed in the revised manuscript, including other-AI usage, feedback perception, and semi-open response themes.
