# Questionnaire Materials

This directory contains the public questionnaire package associated with the paper *More than a Judge: An Empirical Study of Agent-Human Interaction in Crowdsourced Testing Assessment*.

The questionnaire was used as complementary evidence after the four-stage human-subject study. In the revised manuscript, the questionnaire supports the interpretation of how participants understood, trusted, used, and partly transferred the agent-generated feedback.

## Structure

```text
questionnaire/
├── README.md
├── form/
│   ├── Questionnaire_Public_English.md
│   └── Questionnaire_Public_English.pdf
├── program/
│   ├── README.md
│   ├── server.js
│   ├── data/
│   │   └── .gitkeep
│   └── public/
│       ├── admin.html
│       ├── app.js
│       ├── index.html
│       ├── styles.css
│       ├── success.html
│       └── survey.html
└── results/
    ├── questionnaire_responses_public.csv
    ├── questionnaire_results_summary.md
    ├── questionnaire_results_summary.pdf
    └── figures/
        ├── questionnaire_ai_usage.pdf
        ├── questionnaire_feedback_perception.pdf
        ├── questionnaire_feedback_perception_split.pdf
        └── questionnaire_semi_open_themes.pdf
```

## What Is Included

### `form/`

This directory provides the reviewer-facing English version of the questionnaire.

- `Questionnaire_Public_English.pdf` is the recommended file for quick inspection.
- `Questionnaire_Public_English.md` is the editable source used to generate the PDF.

### `program/`

This directory contains a sanitized public version of the questionnaire program used in the study.

- Identity-collection fields have been removed.
- The background item asking how many crowdsourced testing tasks a respondent had completed has been removed.
- Private administration logic is not included in the public package.

For fidelity, the public program remains close to the original deployed collection logic. The English PDF in `form/` should be treated as the main reviewer-facing wording reference.

### `results/`

This directory contains the public questionnaire results package.

- `questionnaire_responses_public.csv` contains anonymized questionnaire responses.
- `questionnaire_results_summary.md` and `questionnaire_results_summary.pdf` summarize the main descriptive findings used to support the manuscript revision.
- `figures/` contains the questionnaire analysis figures used during the revision process.

## Public Sanitization

The questionnaire package has been sanitized for artifact sharing.

- Personal names, student IDs, and submission IP addresses are not included.
- Submission timestamps are not included in the public response table.
- The task-count background item requested for removal is omitted from both the public questionnaire form and the public response table.

## Relation to the Manuscript

The revised manuscript uses the questionnaire as complementary evidence rather than as a replacement for the artifact-based report-quality analyses. The public files here are intended to make that complementary evidence more transparent and easier for reviewers and readers to inspect.
