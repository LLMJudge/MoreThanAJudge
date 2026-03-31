# More than a Judge: An Empirical Study of Agent-Human Interaction in Crowdsourced Testing Assessment

## Overview

This repository is the artifact package for the paper **"More than a Judge: An Empirical Study of Agent-Human Interaction in Crowdsourced Testing Assessment."**

The paper studies how a previously validated multi-dimensional assessment backbone can be used as a **workflow-integrated feedback mechanism** in crowdsourced testing. In particular, it investigates whether assessment-derived feedback can help human testers improve report revision, perform better on later tasks, and transfer some of the learned practices across tasks.

This repository contains the core materials needed to understand the artifact associated with the paper, including:

- the reused **assessment backbone** code,
- a lightweight **viewer and backend** for browsing assessment outputs,
- sanitized **requirement documents** for the three applications used in the study,
- the public **questionnaire package** used to provide complementary participant-centered evidence,
- and **experiment spreadsheets** corresponding to the main RQs in the paper.

This repository is intended to support inspection, understanding, and artifact review of the paper. Sensitive deployment details, credentials, and personally identifiable information have been removed from the public materials.

## Relation to the Prior ASE'25 Paper

This TOSEM repository is related to, but different from, the artifact for the prior ASE'25 paper.

- The **ASE'25 paper** focused on validating the multi-dimensional assessment backbone itself as an LLM-based judging framework for crowdsourced testing reports.
- The **TOSEM paper** reuses that validated backbone and studies a new question: how the backbone behaves when its outputs are transformed into actionable feedback for human testers inside a multi-stage workflow.

Accordingly, this repository is not just a copy of the ASE'25 code release. It packages the backbone together with the workflow-facing materials that are relevant to the journal study, including requirement documents and experiment summaries aligned with the paper's human-subject evaluation.

## Repository Structure

```text
git/
├── README.md
├── code/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── assessment_backbone/
│   │   ├── main.py
│   │   ├── adequacy_agent.py
│   │   ├── textual_agent.py
│   │   ├── competitive_agent.py
│   │   ├── prompts.py
│   │   ├── config.py
│   │   ├── supplement_adequacy_merge.py
│   │   ├── command_usage.md
│   │   ├── data/
│   │   └── logs/
│   ├── backend/
│   │   ├── requirements.txt
│   │   └── app/
│   │       └── main.py
│   └── viewer/
│       ├── index.html
│       ├── projects.html
│       ├── requirement_viewer.html
│       ├── textual_reviewer.html
│       └── admin-settings.html
├── documents/
│   ├── APP1_Supermarket_Management_System_Requirement_Document.pdf
│   ├── APP2_WebShopping_Requirement_Document.pdf
│   └── APP3_ToDoPlan_Requirement_Document.pdf
├── questionnaire/
│   ├── README.md
│   ├── form/
│   │   ├── Questionnaire_Public_English.md
│   │   └── Questionnaire_Public_English.pdf
│   ├── program/
│   │   ├── README.md
│   │   ├── server.js
│   │   ├── data/
│   │   └── public/
│   │       ├── index.html
│   │       ├── survey.html
│   │       ├── success.html
│   │       ├── admin.html
│   │       ├── app.js
│   │       └── styles.css
│   └── results/
│       ├── questionnaire_responses_public.csv
│       ├── questionnaire_results_summary.md
│       └── figures/
│           ├── questionnaire_ai_usage.pdf
│           ├── questionnaire_feedback_perception_split.pdf
│           └── questionnaire_semi_open_themes.pdf
└── experiments/
    ├── RQ1-Baseline.xlsx
    ├── RQ1-Enhancement.xlsx
    ├── RQ2-Pre-Post-feedback.xlsx
    └── RQ3-Skill-Transfer.xlsx
```

## What Each Part Contains

### 1. `code/assessment_backbone/`

This directory contains the core multi-dimensional assessment backbone reused in the journal study.

- `main.py`: the main entry point for running the assessment workflow.
- `adequacy_agent.py`: requirement-coverage assessment based on requirement-tree construction and test-case mapping.
- `textual_agent.py`: textual-quality assessment for test cases and defect reports.
- `competitive_agent.py`: post-hoc competitive assessment based on defect clustering and uniqueness.
- `prompts.py`: prompt templates used by the backbone.
- `config.py`: configuration for model calls and runtime parameters.
- `supplement_adequacy_merge.py`: auxiliary logic related to adequacy processing.
- `command_usage.md`: command-line usage examples for the assessment backbone.

These components correspond to the **assessment foundation** described in the paper. In the TOSEM study, the adequacy and textual dimensions are the basis for generating tester-facing feedback, while competitiveness remains a post-hoc dimension rather than an in-situ intervention.

### 2. `code/backend/` and `code/viewer/`

These directories provide a lightweight web interface for browsing artifact outputs.

- The **backend** is implemented with FastAPI and serves JSON-based assessment outputs.
- The **viewer** contains static pages for browsing projects, textual review results, and requirement-tree information.

Together, these components make it easier to inspect assessment outputs and supporting structures during artifact review.

### 3. `documents/`

This directory contains sanitized English requirement documents for the three applications used in the human-subject study:

- `APP1_Supermarket_Management_System_Requirement_Document.pdf`
- `APP2_WebShopping_Requirement_Document.pdf`
- `APP3_ToDoPlan_Requirement_Document.pdf`

These documents are included because requirement artifacts play a central role in the paper, especially for the **Adequacy** dimension. They describe the functional scope and test targets used to ground requirement-tree construction and coverage mapping.

### 4. `experiments/`

This directory contains experiment spreadsheets aligned with the main RQs in the paper:

- `RQ1-Baseline.xlsx`
- `RQ1-Enhancement.xlsx`
- `RQ2-Pre-Post-feedback.xlsx`
- `RQ3-Skill-Transfer.xlsx`

These files are intended to help reviewers and readers understand the structure of the staged evaluation and the organization of the experimental results reported in the paper.

### 5. `questionnaire/`

This directory contains the public questionnaire package associated with the revised manuscript.

- `form/`: a reviewer-facing English version of the questionnaire.
- `program/`: a sanitized public version of the questionnaire program, with identity-collection fields and the crowd-task-count item removed.
- `results/`: anonymized questionnaire results, a public descriptive summary, and analysis figures.

These materials correspond to the complementary questionnaire evidence discussed in the revised manuscript. They are included to make the questionnaire design and results easier to inspect during artifact review.

## Assessment Backbone Usage

The backbone can be invoked from the command line in the following general form:

```bash
python main.py <app_name> [tester_id] [dimension]
```

Typical examples include:

```bash
python main.py app1
python main.py app1 18
python main.py app1 18 adequacy
python main.py app1 18 textual
python main.py app1 18 competitive
```

Supported dimension modes include:

- `all` (default)
- `adequacy`
- `textual`
- `textual-testcase`
- `textual-defect`
- `competitive`

For more command-line details, see [`code/assessment_backbone/command_usage.md`](code/assessment_backbone/command_usage.md).

## Running the Viewer

The repository also contains a simple Dockerized viewer stack.

From the `code/` directory, you can start it with:

```bash
docker compose up --build
```

By default, the service maps:

- local port `8080` to container port `8000`

The backend expects assessment data under `code/data/`, and the viewer pages are served from `code/viewer/`.

## Artifact Scope and Sanitization

This public repository is intentionally curated for paper review and artifact inspection.

- Sensitive deployment URLs have been removed from the public requirement documents.
- Credentials and personal identifiers have been removed.
- The requirement documents included here are sanitized English versions prepared for public sharing.
- The repository focuses on the materials needed to understand the paper's assessment backbone, workflow setting, and experimental organization.

## Paper-Oriented Reading Guide

If you are reading this repository together with the paper, the following mapping may be helpful:

- **Assessment backbone**: `code/assessment_backbone/`
- **Workflow inspection / result browsing**: `code/backend/` and `code/viewer/`
- **Requirement artifacts for APP1-APP3**: `documents/`
- **Experiment organization for RQ1-RQ3**: `experiments/`
- **Questionnaire form, program, and results**: `questionnaire/`

## Contact

For questions about the repository or the paper, please contact the corresponding authors through the addresses listed in the manuscript.
