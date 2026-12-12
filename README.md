# Student Risk Assistant

A web app that checks if a student is at risk and drafts an outreach message.

**Live demo:** http://student-risk-env.eba-wpk2hdkr.us-east-1.elasticbeanstalk.com
Try `HCD-0248` (at risk) or `HCD-0245` (not at risk). Available until March 2027.

## Screenshots
![At-risk student](at-risk.png)
![Student not at risk](not-at-risk.png)

## How it works
1. Enter a student ID
2. The app checks attendance (under 75%) and final score (under 60)
3. For at-risk students, it explains why and drafts a message with Gemini

## Tools
Python, Gemini API, Docker, AWS Elastic Beanstalk

## Evaluation
The repo includes scripts and spreadsheets used to evaluate the generated messages.

## Data
All student data is simulated.

## Related project
[HCD Student Performance Dashboard](https://github.com/khtibimane/HCD-Student-Performance-Dashboard)
