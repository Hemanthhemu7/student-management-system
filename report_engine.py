"""Grade, statistics, and transcript engine for Student Management System (v2.0).

Zero external dependencies. Adds:
- Letter grade & 10-point GPA calculation
- Class statistics (average, median, highest, lowest, pass rate, topper)
- Grade distribution histogram
- RFC-4180 CSV export & formatted student transcript generator
"""

import csv
import io
import statistics
from collections import Counter
from typing import Dict, Iterable, List


def score_to_grade(marks: float) -> dict:
    """Convert a 0-100 mark into letter grade, grade points (10-pt), and status."""
    m = max(0.0, min(100.0, float(marks)))
    if m >= 90:
        return {"grade": "A+", "points": 10.0, "status": "Pass"}
    if m >= 80:
        return {"grade": "A", "points": 9.0, "status": "Pass"}
    if m >= 70:
        return {"grade": "B+", "points": 8.0, "status": "Pass"}
    if m >= 60:
        return {"grade": "B", "points": 7.0, "status": "Pass"}
    if m >= 50:
        return {"grade": "C", "points": 6.0, "status": "Pass"}
    if m >= 40:
        return {"grade": "D", "points": 5.0, "status": "Pass"}
    return {"grade": "F", "points": 0.0, "status": "Fail"}


def class_statistics(students: Iterable[dict], pass_mark: float = 40.0) -> dict:
    """Compute aggregate statistics and grade distribution across students."""
    records = list(students)
    if not records:
        return {
            "count": 0,
            "average": 0.0,
            "median": 0.0,
            "highest": 0.0,
            "lowest": 0.0,
            "pass_rate_pct": 0.0,
            "topper": None,
            "grade_distribution": {},
        }

    marks_list = [float(s.get("marks", 0.0)) for s in records]
    topper_rec = max(records, key=lambda s: float(s.get("marks", 0.0)))
    passed = sum(1 for m in marks_list if m >= pass_mark)
    grades = Counter(score_to_grade(m)["grade"] for m in marks_list)

    return {
        "count": len(records),
        "average": round(statistics.mean(marks_list), 2),
        "median": round(statistics.median(marks_list), 2),
        "highest": round(max(marks_list), 2),
        "lowest": round(min(marks_list), 2),
        "pass_rate_pct": round((passed / len(records)) * 100, 1),
        "topper": {"name": topper_rec.get("name", ""), "marks": float(topper_rec.get("marks", 0.0))},
        "grade_distribution": dict(sorted(grades.items())),
    }


def export_students_csv(students: Iterable[dict]) -> str:
    """Export student records with computed grades to RFC-4180 CSV."""
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["Name", "Marks", "Grade", "Grade Points", "Status"])
    for s in students:
        marks = float(s.get("marks", 0.0))
        g = score_to_grade(marks)
        writer.writerow([s.get("name", ""), f"{marks:.1f}", g["grade"], g["points"], g["status"]])
    return buf.getvalue()


def format_transcript(student: dict) -> str:
    """Render a clean printable TXT transcript for a single student."""
    name = student.get("name", "Unknown")
    marks = float(student.get("marks", 0.0))
    g = score_to_grade(marks)
    return (
        "========================================\n"
        "STUDENT PERFORMANCE TRANSCRIPT\n"
        "----------------------------------------\n"
        f"Student Name : {name}\n"
        f"Marks        : {marks:.1f} / 100\n"
        f"Grade        : {g['grade']} ({g['points']} / 10.0)\n"
        f"Result       : {g['status']}\n"
        "========================================\n"
    )
