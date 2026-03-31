# Questionnaire Program

This directory contains a **sanitized public version** of the questionnaire program used in the study.

## Notes on the Public Version

Compared with the internal data-collection version, this public version has been adjusted for artifact sharing:

- identity-collection fields have been removed,
- private administration functionality is not included,
- and the background item asking respondents how many crowdsourced testing tasks they had completed has been removed from the public questionnaire.

The public program preserves the structure of the post-task questionnaire used in the study while avoiding unnecessary exposure of private information.

For reviewer-friendly reading, the English wording of the public questionnaire is provided separately in:

- `../form/Questionnaire_Public_English.pdf`
- `../form/Questionnaire_Public_English.md`

## Structure

```text
program/
├── README.md
├── server.js
├── data/
└── public/
    ├── index.html
    ├── survey.html
    ├── success.html
    ├── admin.html
    ├── app.js
    └── styles.css
```

## How to Run

No third-party dependencies are required beyond Node.js.

```bash
cd questionnaire/program
node server.js
```

By default, the program listens on:

```text
http://0.0.0.0:3000
```

You can also specify a different port:

```bash
PORT=8080 node server.js
```

## Output

Submitted responses are written to:

- `data/responses.jsonl`
- `data/responses.csv`

These files are created automatically after the first submission.
