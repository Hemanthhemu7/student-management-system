"""Automated tests for Python Student Management System."""

import json
import pytest

import Student_Management as sm


@pytest.fixture
def isolated_students(tmp_path, monkeypatch):
    data_file = tmp_path / "students.json"
    monkeypatch.setattr(sm, "DATA_FILE", data_file)
    monkeypatch.setattr(sm, "students", [])
    return data_file


def test_load_students_handles_missing_and_invalid(isolated_students):
    data_file = isolated_students
    sm.load_students()
    assert sm.students == []

    data_file.write_text("{corrupt json", encoding="utf-8")
    sm.load_students()
    assert sm.students == []

    data_file.write_text('[{"name": "Hemanth", "marks": 90}, {"bad": 1}]', encoding="utf-8")
    sm.load_students()
    assert sm.students == [{"name": "Hemanth", "marks": 90}]


def test_add_student_prevents_duplicates(isolated_students, monkeypatch, capsys):
    data_file = isolated_students
    inputs = iter(["Alice", "88"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    sm.add_student()

    assert len(sm.students) == 1
    assert json.loads(data_file.read_text(encoding="utf-8"))[0] == {"name": "Alice", "marks": 88}

    # Case-insensitive duplicate
    monkeypatch.setattr("builtins.input", lambda _: "  alice  ")
    sm.add_student()
    assert len(sm.students) == 1
    assert "already exists" in capsys.readouterr().out


def test_get_marks_validation(monkeypatch, capsys):
    inputs = iter(["abc", "105", "-2", "75"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert sm.get_marks() == 75
    out = capsys.readouterr().out
    assert "whole numbers" in out
    assert "between 0 and 100" in out


def test_search_update_and_delete_student(isolated_students, monkeypatch, capsys):
    sm.students.append({"name": "Bob Kumar", "marks": 70})
    sm.save_students()

    monkeypatch.setattr("builtins.input", lambda _: "bob")
    sm.search_student()
    assert "Bob Kumar" in capsys.readouterr().out

    update_inputs = iter(["bob kumar", "95"])
    monkeypatch.setattr("builtins.input", lambda _: next(update_inputs))
    sm.update_student()
    assert sm.find_student("Bob Kumar")["marks"] == 95

    delete_inputs = iter(["Bob Kumar", "yes"])
    monkeypatch.setattr("builtins.input", lambda _: next(delete_inputs))
    sm.delete_student()
    assert sm.students == []
