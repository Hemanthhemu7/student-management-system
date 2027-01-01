"""Unit tests for v2.0 student report engine."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from report_engine import class_statistics, export_students_csv, format_transcript, score_to_grade

SAMPLE = [
    {"name": "Asha", "marks": 92},
    {"name": "Kiran", "marks": 75},
    {"name": "Rahul", "marks": 35},
]


def test_score_to_grade():
    assert score_to_grade(95)["grade"] == "A+"
    assert score_to_grade(82)["grade"] == "A"
    assert score_to_grade(65)["grade"] == "B"
    assert score_to_grade(30)["status"] == "Fail"


def test_class_statistics():
    stats = class_statistics(SAMPLE)
    assert stats["count"] == 3
    assert stats["topper"]["name"] == "Asha"
    assert stats["highest"] == 92.0
    assert stats["pass_rate_pct"] == 66.7
    assert stats["median"] == 75.0


def test_csv_and_transcript():
    csv_out = export_students_csv(SAMPLE)
    assert "Name,Marks,Grade,Grade Points,Status" in csv_out
    assert "Asha,92.0,A+,10.0,Pass" in csv_out

    txt = format_transcript(SAMPLE[0])
    assert "Asha" in txt and "A+" in txt
