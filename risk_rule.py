def check_student(row):
    """Return whether a student is at risk, and the reasons why."""
    reasons = []

    if row["Attendance_Pct"] < 0.75:
        reasons.append(f"attendance is {row['Attendance_Pct']:.0%}, below the 75% target")

    if row["Final_Score"] < 60:
        reasons.append(f"final score is {row['Final_Score']}, below 60")

    return {
        "student_id": row["Student_ID"],
        "at_risk": len(reasons) > 0,
        "reasons": reasons,
    }
