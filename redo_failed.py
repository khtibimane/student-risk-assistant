import re
import time

import pandas as pd

from risk_rule import check_student
from outreach import write_outreach_message

FAIL_TEXT = "Could not generate a message right now"

students = pd.read_excel("HCD_Student_Performance_Dashboard.xlsx", sheet_name="Clean_Data")
rows = pd.read_excel("eval_results.xlsx", dtype=object)


def numbers_in(text):
    return set(re.findall(r"\d+", text))


failed = rows.index[rows["message"].astype(str).str.startswith(FAIL_TEXT)].tolist()
print("Rows to redo:", len(failed))

for n, i in enumerate(failed, start=1):
    student_id = rows.at[i, "student_id"]
    result = check_student(students[students["Student_ID"] == student_id].iloc[0])
    message = write_outreach_message(result)

    if message.startswith(FAIL_TEXT):
        print(f"{n}/{len(failed)} still failed: {student_id}")
    else:
        reasons_text = "; ".join(result["reasons"])
        rows.at[i, "message"] = message
        rows.at[i, "sentence_count"] = len(re.findall(r"[.!?](?:\s|$)", message))
        rows.at[i, "numbers_not_in_reasons"] = ", ".join(sorted(numbers_in(message) - numbers_in(reasons_text)))
        print(f"{n}/{len(failed)} done")

    time.sleep(15)   # slower pace to stay under the free-tier limit

rows.to_excel("eval_results.xlsx", index=False)
print("Saved eval_results.xlsx")