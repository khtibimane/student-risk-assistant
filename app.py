import pandas as pd
from flask import Flask, jsonify
from risk_rule import check_student
from outreach import write_outreach_message

app = Flask(__name__)

df = pd.read_excel("HCD_Student_Performance_Dashboard.xlsx", sheet_name="Clean_Data")

PAGE = """
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Student Risk Assistant</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 640px; margin: 40px auto; padding: 0 16px; color: #222; }
    h1 { font-size: 24px; }
    input { padding: 8px; font-size: 16px; width: 200px; }
    button { padding: 8px 16px; font-size: 16px; cursor: pointer; }
    .card { margin-top: 24px; padding: 16px; border: 1px solid #ccc; border-radius: 8px; }
    .risk { color: #b00020; font-weight: bold; }
    .ok { color: #1b7f3b; font-weight: bold; }
    .msg { background: #f5f5f5; padding: 12px; border-radius: 6px; margin-top: 8px; }
    .hint { color: #666; font-size: 14px; }
  </style>
</head>
<body>
  <h1>Student Risk Assistant</h1>
  <p class="hint">Demo with simulated data. Try HCD-0240.</p>
  <input id="sid" placeholder="Student ID" value="HCD-0240">
  <button onclick="lookup()">Check student</button>
  <div id="out"></div>

  <script>
    async function lookup() {
      const id = document.getElementById("sid").value.trim();
      const out = document.getElementById("out");
      out.innerHTML = "";
      const card = document.createElement("div");
      card.className = "card";
      out.appendChild(card);
      card.textContent = "Checking...";

      const r = await fetch("/student/" + encodeURIComponent(id));
      const data = await r.json();
      if (!r.ok) {
        card.textContent = data.error;
        return;
      }

      card.innerHTML = "";
      const status = document.createElement("div");
      status.className = data.at_risk ? "risk" : "ok";
      status.textContent = data.at_risk ? "At risk" : "Not at risk";
      card.appendChild(status);

      if (!data.at_risk) return;

      const why = document.createElement("p");
      why.textContent = "Why: " + data.reasons.join("; ");
      card.appendChild(why);

      const msg = document.createElement("div");
      msg.className = "msg";
      msg.textContent = "Writing message...";
      card.appendChild(msg);

      const r2 = await fetch("/student/" + encodeURIComponent(id) + "/message");
      const data2 = await r2.json();
      msg.textContent = data2.message;
    }
  </script>
</body>
</html>
"""


@app.route("/")
def home():
    return PAGE


@app.route("/student/<student_id>")
def student(student_id):
    match = df[df["Student_ID"] == student_id]
    if match.empty:
        return jsonify({"error": f"No student with ID {student_id}"}), 404
    return jsonify(check_student(match.iloc[0]))


@app.route("/student/<student_id>/message")
def student_message(student_id):
    match = df[df["Student_ID"] == student_id]
    if match.empty:
        return jsonify({"error": f"No student with ID {student_id}"}), 404
    result = check_student(match.iloc[0])
    return jsonify({**result, "message": write_outreach_message(result)})


if __name__ == "__main__":
    app.run(debug=True)