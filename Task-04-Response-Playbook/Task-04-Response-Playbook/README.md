# Task 04 – Write Response Playbook

## Project purpose
Create a defensive incident response playbook from fictional practice alerts. This project is offline and does not perform live testing or containment.

## Files
- `input/practice-data.csv` – original 24-record, 6-field practice input.
- `input/data-dictionary.csv` – supplied field definitions and units.
- `input/validation-template.csv` – supplied three-case validation template.
- `analyze_alerts.py` – offline CSV validation and triage script.
- `response_playbook.md` – containment and escalation guidance.
- `output/processed-alerts.csv` – generated triage output.
- `evidence/validation-results.csv` – expected/observed test results.
- `evidence/test-log.txt` – concise execution evidence.

## Requirements
Python 3.9 or newer. No third-party packages are required.

## Run
From the repository root:
```bash
python analyze_alerts.py
```
Optional paths:
```bash
python analyze_alerts.py --input input/practice-data.csv --output output/processed-alerts.csv
```

## Workflow
1. Keep the supplied source CSV unchanged in `input/`.
2. Run the script to validate required columns and severity values.
3. Review `output/processed-alerts.csv`.
4. Review the three offline validation cases in `evidence/validation-results.csv`.

## Assumptions and limitations
The dataset is fictional. The script performs local file processing only. It does not connect to real systems, validate the truth of an alert, or execute containment. Severity-to-action mappings are illustrative and should be adapted to approved organizational policy.
