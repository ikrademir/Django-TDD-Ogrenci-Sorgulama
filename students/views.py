from django.shortcuts import render
from student_data import STUDENTS
from student_search import find_student


def search(request):
    student_no = request.GET.get("student_no", "").strip()
    context = {}

    if student_no:
        result = find_student(STUDENTS, student_no)
        if result:
            context["message"] = "Öğrenci bulundu."
            context["student"] = result
        else:
            context["message"] = "Öğrenci bulunamadı."
    else:
        context["message"] = "Öğrenci numarası giriniz."

    return render(request, "students/search.html", context)