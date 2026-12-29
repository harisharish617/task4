# Defensive Incident Response Playbook

## Purpose and scope
This playbook provides offline, defensive containment and escalation guidance for the fictional practice alerts supplied with Task 04. It is guidance only: no live testing, production access, account access, or automated containment is performed.

## Input fields
The source CSV uses exactly these fields:
- `alert_id`: synthetic alert identifier; preserve as text.
- `timestamp`: ISO date/time value (UTC `Z` in the supplied sample).
- `asset`: fictional lab asset identifier.
- `event`: event label from the fictional practice case.
- `severity`: `low`, `medium`, `high`, or `critical`.
- `source`: fictional event source.

Missing values are not silently replaced. The program reports missing required columns and rejects unsupported or blank severity values.

## Triage and response guidance
| Severity | Initial defensive guidance | Escalation |
|---|---|---|
| Low | Record the alert and monitor for recurrence or related activity. | Asset/service owner through routine review. |
| Medium | Validate context and preserve relevant logs; correlate with nearby alerts. | Security analyst; escalate if repeated or corroborated. |
| High | Prioritize investigation, preserve evidence, and have the authorized team assess containment options. | Security lead and asset owner immediately. |
| Critical | Start incident coordination and request an urgent containment decision from authorized responders. | Incident lead and designated management immediately. |

## Containment principles
1. Confirm the alert and identify the affected fictional asset.
2. Preserve timestamps, source details, and relevant logs before any authorized change.
3. Have the designated incident lead and asset owner decide whether containment is appropriate.
4. If containment is approved in a real environment, only authorized personnel should execute the organization's approved procedure.
5. Record the decision, owner, time, rationale, and validation evidence.
6. Do not perform disruptive actions based solely on this simulated dataset.

## Escalation record
Record: alert ID, severity, asset, summary, evidence location, analyst, escalation recipient, time notified, decision, and next review time.

## Limitations and assumptions
- All supplied records are synthetic practice data, not real incidents.
- Severity labels are accepted only from the four documented values.
- Event names are not treated as proof of compromise.
- Recommendations are generic and must be adapted to an organization's approved policies.
- The script does not access networks, endpoints, accounts, or production systems and does not perform containment.
