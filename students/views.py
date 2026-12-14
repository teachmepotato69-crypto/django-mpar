from django.shortcuts import render

from .models import Student, Teacher


def home(request):
    mpar_context = {
        "mpar_student_count": Student.objects.count(),
        "mpar_teacher_count": Teacher.objects.count(),
    }
    return render(request, "students/home.html", mpar_context)


def about(request):
    return render(request, "students/about.html")
