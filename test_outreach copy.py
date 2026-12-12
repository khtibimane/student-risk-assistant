import pandas as pd
from risk_rule import check_student
from outreach import write_outreach_message

df = pd.read_excel("HCD_Student_Performance_Dashboard.xlsx", sheet_name="Clean_Data")

for student_id in ["HCD-0240", "HCD-0105"]:
    row = df[df["Student_ID"] == student_id].iloc[0]
    result = check_student(row)
    print(student_id, result)
    print(write_outreach_message(result))
    print("-" * 40)