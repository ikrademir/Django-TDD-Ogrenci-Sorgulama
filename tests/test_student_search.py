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

def test_s8_source_list_unchanged_and_repeated_queries_consistent():
    snapshot = [dict(student) for student in STUDENTS]

    first_result = find_student(STUDENTS, "02026004")
    second_result = find_student(STUDENTS, "02026004")

    assert first_result == {"student_no": "02026004", "full_name": "Oğuz Eren"}
    assert second_result == first_result
    assert STUDENTS == snapshot
    assert [s["student_no"] for s in STUDENTS] == [
        "20260001",
        "20260002",
        "20260003",
        "02026004",
    ]

def test_e1_trims_surrounding_whitespace_and_handles_whitespace_only():
    assert find_student(STUDENTS, "  20260001  ") == {
        "student_no": "20260001",
        "full_name": "Ada Deniz",
    }
    assert find_student(STUDENTS, "   ") is None