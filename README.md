# 🎓 Student Risk Assistant

**Finds students who need support and drafts the outreach message for staff.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini_API-8E75B2?logo=googlegemini&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![AWS](https://img.shields.io/badge/AWS_Elastic_Beanstalk-232F3E)

### 🔗 [Try the live demo](http://student-risk-env.eba-wpk2hdkr.us-east-1.elasticbeanstalk.com)
Enter `HCD-0248` (at risk) or `HCD-0245` (not at risk). Available until March 2027.

## The problem
Staff need to spot struggling students early, explain why, and contact them in a supportive way. This app does it in one step.

## Demo
| At risk | Not at risk |
|---|---|
| ![At-risk result](at-risk.png) | ![Not at risk result](not-at-risk.png) |

## How it works
```mermaid
flowchart LR
    A[Student ID] --> B{Attendance < 75%<br>or score < 60?}
    B -- No --> C[Not at risk]
    B -- Yes --> D[Show the reason]
    D --> E[Gemini drafts a message]
```

**Design choice:** a clear rule decides who is at risk, and AI only writes the message. This keeps every decision easy to explain.

## Project files
| File | Purpose |
|---|---|
| `app.py` | Web app |
| `risk_rule.py` | Risk logic |
| `outreach.py` | Message drafting |
| `run_eval.py`, `eval_*.xlsx` | Testing the AI messages |
| `Dockerfile` | Container for deployment |

## Data
All student data is simulated.

## Related project
[HCD Student Performance Dashboard](https://github.com/khtibimane/HCD-Student-Performance-Dashboard): the Excel analysis behind this app.
