from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from teacher.models import Teacher

from .forms import StudentForm
from .models import Student


def home(request):
    mpar_context = {
        "mpar_student_count": Student.objects.count(),
        "mpar_teacher_count": Teacher.objects.count(),
    }
    return render(request, "student/home.html", mpar_context)


def about(request):
    return render(request, "student/about.html")


def student_list(request):
    mpar_students = Student.objects.all().order_by("mpar_student_id")
    return render(request, "student/student_list.html", {"mpar_students": mpar_students})


def student_detail(request, mpar_pk):
    mpar_student = get_object_or_404(Student, pk=mpar_pk)
    return render(request, "student/student_detail.html", {"mpar_student": mpar_student})


def student_create(request):
    if request.method == "POST":
        mpar_form = StudentForm(request.POST)
        if mpar_form.is_valid():
            mpar_form.save()
            messages.success(request, "Student added successfully.")
            return redirect("student_list")
    else:
        mpar_form = StudentForm()

    return render(
        request,
        "student/student_form.html",
        {"mpar_form": mpar_form, "mpar_title": "Add Student"},
    )


def student_update(request, mpar_pk):
    mpar_student = get_object_or_404(Student, pk=mpar_pk)
    if request.method == "POST":
        mpar_form = StudentForm(request.POST, instance=mpar_student)
        if mpar_form.is_valid():
            mpar_form.save()
            messages.success(request, "Student updated successfully.")
            return redirect("student_list")
    else:
        mpar_form = StudentForm(instance=mpar_student)

    return render(
        request,
        "student/student_form.html",
        {"mpar_form": mpar_form, "mpar_title": "Update Student"},
    )


def student_delete(request, mpar_pk):
    mpar_student = get_object_or_404(Student, pk=mpar_pk)
    if request.method == "POST":
        mpar_student.delete()
        messages.success(request, "Student deleted successfully.")
        return redirect("student_list")

    return render(
        request,
        "student/student_confirm_delete.html",
        {"mpar_student": mpar_student},
    )
