from django.shortcuts import render


def search(request):
    """Öğrenci sorgulama sayfasını ilk açılış mesajıyla gösterir."""
    context = {"message": "Öğrenci numarası giriniz."}
    return render(request, "students/search.html", context)
