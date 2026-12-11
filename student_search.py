"""Öğrencilerin testlerden başlayarak tamamlayacağı arama işlevi."""

def find_student(students, student_no):
    cleaned_no = student_no.strip()
    if not cleaned_no:
        return None

    for student in students:
        if student["student_no"] == cleaned_no:
            return student
    return None
