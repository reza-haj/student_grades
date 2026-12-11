import pytest

from student_grades import SUBJECTS, best_and_worst, load_students, students_averages


def test_load_students(tmp_path):
    file = tmp_path / "students.csv"

    file.write_text("نام,ریاضی,علوم,ادبیات\nرضا,16,17,18\n", encoding="utf-8")

    result = load_students(file)

    assert result == {"رضا": {"ریاضی": 16, "علوم": 17, "ادبیات": 18}}


def test_load_students_invalid_grade(tmp_path):
    file = tmp_path / "students.csv"

    file.write_text("نام,ریاضی,علوم,ادبیات\nرضا,abc,17,18\n", encoding="utf-8")

    with pytest.raises(ValueError, match="row 2"):
        load_students(file)


def test_load_students_missing_column(tmp_path):
    file = tmp_path / "students.csv"

    file.write_text("نام,ریاضی,علوم\nرضا,16,17\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Missing columns"):
        load_students(file)


def test_load_students_missing_name(tmp_path):
    file = tmp_path / "students.csv"

    file.write_text("نام,ریاضی,علوم,ادبیات\n,16,17,18\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Missing student name"):
        load_students(file)


def test_load_students_empty_file(tmp_path):
    file = tmp_path / "students.csv"
    file.write_text("", encoding="utf-8")

    with pytest.raises(ValueError):
        load_students(file)


def test_students_averages():
    students = {"رضا": {"ریاضی": 16, "علوم": 17, "ادبیات": 18}}

    result = students_averages(students)

    assert result == {"رضا": 17}


def test_students_averages_multiple():
    students = {
        "رضا": {"ریاضی": 16, "علوم": 17, "ادبیات": 18},
        "علی": {"ریاضی": 14, "علوم": 15, "ادبیات": 16},
    }

    result = students_averages(students)

    assert result == {"رضا": 17, "علی": 15}


def test_average_with_four_subjects():
    students = {"رضا": {"ریاضی": 16, "علوم": 17, "ادبیات": 18, "فیزیک": 19}}

    result = students_averages(students)

    assert result == {"رضا": 17.5}


def test_students_averages_empty():
    assert students_averages({}) == {}


def test_subjects():
    assert SUBJECTS == ("ریاضی", "علوم", "ادبیات")


def test_best_and_worst():
    students = {
        "رضا": {"ریاضی": 16, "علوم": 17, "ادبیات": 18},
        "علی": {"ریاضی": 20, "علوم": 15, "ادبیات": 14},
        "سارا": {"ریاضی": 12, "علوم": 19, "ادبیات": 20},
    }

    best, worst = best_and_worst(students, "ریاضی")

    assert best == "علی"
    assert worst == "سارا"


def test_best_and_worst_single_student():
    students = {"رضا": {"ریاضی": 16, "علوم": 17, "ادبیات": 18}}

    best, worst = best_and_worst(students, "ریاضی")

    assert best == "رضا"
    assert worst == "رضا"


def test_best_and_worst_equal_grades():
    students = {"رضا": {"ریاضی": 18}, "علی": {"ریاضی": 18}}

    best, worst = best_and_worst(students, "ریاضی")

    assert best in students
    assert worst in students
    assert students[best]["ریاضی"] == 18
    assert students[worst]["ریاضی"] == 18


def test_load_students_header_only(tmp_path):
    file = tmp_path / "students.csv"
    file.write_text("نام,ریاضی,علوم,ادبیات\n", encoding="utf-8")

    result = load_students(file)

    assert result == {}


def test_load_students_duplicate_name(tmp_path):
    file = tmp_path / "students.csv"
    file.write_text(
        "نام,ریاضی,علوم,ادبیات\nرضا,16,17,18\nرضا,19,18,17\n", encoding="utf-8"
    )

    with pytest.raises(ValueError, match="Duplicate student name"):
        load_students(file)


def test_load_students_with_utf8_bom(tmp_path):
    file = tmp_path / "students.csv"

    file.write_text("نام,ریاضی,علوم,ادبیات\nرضا,16,17,18\n", encoding="utf-8-sig")

    result = load_students(file)

    assert result == {"رضا": {"ریاضی": 16, "علوم": 17, "ادبیات": 18}}
