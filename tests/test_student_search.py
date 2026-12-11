"""find_student için birim testleri (senaryo sırasıyla)."""
from student_data import STUDENTS
from student_search import find_student


def test_s2_find_student_returns_matching_record():
    result = find_student(STUDENTS, "20260001")

    assert result == {"student_no": "20260001", "full_name": "Ada Deniz"}

def test_s3_find_student_returns_second_record():
    result = find_student(STUDENTS, "20260002")
    assert result is not None
    assert result["student_no"] == "20260002"
    assert result["full_name"] == "Ege Kaya"


def test_s4_unknown_student_returns_none():
    result = find_student(STUDENTS, "99999999")

    assert result is None


def test_s5_partial_match_returns_none():
    result = find_student(STUDENTS, "2026")
    assert result is None


def test_s6_empty_student_no_returns_none():
    result = find_student(STUDENTS, "")

    assert result is None