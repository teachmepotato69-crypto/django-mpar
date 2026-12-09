from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudentForm
from .models import Student


def home(request):
    return render(request, "students/home.html")


def about(request):
    return render(request, "students/about.html")


# READ
def student_list(request):
    mpar_students = Student.objects.all().order_by("mpar_student_id")
    mpar_context = {"mpar_students": mpar_students}
    return render(request, "students/student_list.html", mpar_context)


def student_detail(request, mpar_pk):
    mpar_student = get_object_or_404(Student, pk=mpar_pk)
    return render(request, "students/student_detail.html", {"mpar_student": mpar_student})


# CREATE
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
        "students/student_form.html",
        {"mpar_form": mpar_form, "mpar_title": "Add Student"},
    )


# UPDATE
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
        "students/student_form.html",
        {"mpar_form": mpar_form, "mpar_title": "Update Student"},
    )


# DELETE
def student_delete(request, mpar_pk):
    mpar_student = get_object_or_404(Student, pk=mpar_pk)

    if request.method == "POST":
        mpar_student.delete()
        messages.success(request, "Student deleted successfully.")
        return redirect("student_list")

    return render(
        request,
        "students/student_confirm_delete.html",
        {"mpar_student": mpar_student},
    )
