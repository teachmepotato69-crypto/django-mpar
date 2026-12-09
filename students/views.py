from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudentForm, TeacherForm
from .models import Student, Teacher


def home(request):
    mpar_context = {
        "mpar_student_count": Student.objects.count(),
        "mpar_teacher_count": Teacher.objects.count(),
    }
    return render(request, "students/home.html", mpar_context)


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


# TEACHER CRUD
def teacher_list(request):
    mpar_teachers = Teacher.objects.all().order_by("mpar_teacher_id")
    return render(request, "students/teacher_list.html", {"mpar_teachers": mpar_teachers})


def teacher_detail(request, mpar_pk):
    mpar_teacher = get_object_or_404(Teacher, pk=mpar_pk)
    return render(request, "students/teacher_detail.html", {"mpar_teacher": mpar_teacher})


def teacher_create(request):
    if request.method == "POST":
        mpar_form = TeacherForm(request.POST)
        if mpar_form.is_valid():
            mpar_form.save()
            messages.success(request, "Teacher added successfully.")
            return redirect("teacher_list")
    else:
        mpar_form = TeacherForm()

    return render(request, "students/teacher_form.html", {
        "mpar_form": mpar_form,
        "mpar_title": "Add Teacher",
    })


def teacher_update(request, mpar_pk):
    mpar_teacher = get_object_or_404(Teacher, pk=mpar_pk)

    if request.method == "POST":
        mpar_form = TeacherForm(request.POST, instance=mpar_teacher)
        if mpar_form.is_valid():
            mpar_form.save()
            messages.success(request, "Teacher updated successfully.")
            return redirect("teacher_list")
    else:
        mpar_form = TeacherForm(instance=mpar_teacher)

    return render(request, "students/teacher_form.html", {
        "mpar_form": mpar_form,
        "mpar_title": "Update Teacher",
    })


def teacher_delete(request, mpar_pk):
    mpar_teacher = get_object_or_404(Teacher, pk=mpar_pk)

    if request.method == "POST":
        mpar_teacher.delete()
        messages.success(request, "Teacher deleted successfully.")
        return redirect("teacher_list")

    return render(request, "students/teacher_confirm_delete.html", {
        "mpar_teacher": mpar_teacher,
    })
