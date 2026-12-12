import os
import re
import time

import pandas as pd

from risk_rule import check_student
from outreach import write_outreach_message

FAIL_TEXT = "Could not generate a message right now"
BANNED = ["flagged", "at risk", "struggling"]
OUT = "eval_v2_same15.xlsx"

students = pd.read_excel("HCD_Student_Performance_Dashboard.xlsx", sheet_name="Clean_Data")
v1 = pd.read_excel("eval_v1.xlsx", dtype=object)
v1 = v1[~v1["message"].astype(str).str.startswith(FAIL_TEXT)]


def numbers_in(text):
    return set(re.findall(r"\d+", text))


done = {}
if os.path.exists(OUT):
    for _, r in pd.read_excel(OUT, dtype=object).iterrows():
        done[r["student_id"]] = r.to_dict()

print("Students to run:", len(v1), "| already done:", len(done))

for n, (_, row) in enumerate(v1.iterrows(), start=1):
    sid = row["student_id"]
    if sid in done:
        continue
    result = check_student(students[students["Student_ID"] == sid].iloc[0])
    message = write_outreach_message(result)
    if not message or message.startswith(FAIL_TEXT):
        print(f"{n}: still failed: {sid}")
    else:
        reasons_text = "; ".join(result["reasons"])
        extra = sorted(numbers_in(message) - numbers_in(reasons_text))
        banned = [w for w in BANNED if w in message.lower()]
        done[sid] = {
            "student_id": sid,
            "reasons": reasons_text,
            "message_v1": row["message"],
            "message_v2": message,
            "invented_numbers_v2": ", ".join(extra),
            "banned_words_v2": ", ".join(banned),
            "v1_accurate": row.get("accurate (1/0)"),
            "v1_kind": row.get("kind (1/0)"),
            "v1_usable": row.get("usable (1/0)"),
        }
        pd.DataFrame(list(done.values())).to_excel(OUT, index=False)
        print(f"{n}: done {sid}")
    time.sleep(15)

print("Finished. Done:", len(done), "of", len(v1))