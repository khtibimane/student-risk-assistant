import random
import re
import time

import pandas as pd

from risk_rule import check_student
from outreach import write_outreach_message

df = pd.read_excel("HCD_Student_Performance_Dashboard.xlsx", sheet_name="Clean_Data")

# Find every at-risk student, then pick 30 at random (seed makes it repeatable)
results = [check_student(row) for _, row in df.iterrows()]
at_risk = [r for r in results if r["at_risk"]]
print("At-risk students:", len(at_risk))

random.seed(1)
sample = random.sample(at_risk, 30)


def numbers_in(text):
    return set(re.findall(r"\d+", text))


rows = []
for i, result in enumerate(sample, start=1):
    reasons_text = "; ".join(result["reasons"])
    message = write_outreach_message(result)

    rows.append({
        "student_id": result["student_id"],
        "reasons": reasons_text,
        "message": message,
        "sentence_count": len(re.findall(r"[.!?](?:\s|$)", message)),
        "numbers_not_in_reasons": ", ".join(sorted(numbers_in(message) - numbers_in(reasons_text))),
        "accurate (1/0)": "",
        "kind (1/0)": "",
        "usable (1/0)": "",
        "notes": "",
    })
    print(f"{i}/30 done")
    time.sleep(2)   # small pause to stay within the free-tier limits

pd.DataFrame(rows).to_excel("eval_results.xlsx", index=False)
print("Saved eval_results.xlsx")