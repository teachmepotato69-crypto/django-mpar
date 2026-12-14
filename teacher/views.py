from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TeacherForm
from .models import Teacher


def teacher_list(request):
    mpar_teachers = Teacher.objects.all().order_by("mpar_teacher_id")
    return render(request, "teacher/teacher_list.html", {"mpar_teachers": mpar_teachers})


def teacher_detail(request, mpar_pk):
    mpar_teacher = get_object_or_404(Teacher, pk=mpar_pk)
    return render(request, "teacher/teacher_detail.html", {"mpar_teacher": mpar_teacher})


def teacher_create(request):
    if request.method == "POST":
        mpar_form = TeacherForm(request.POST)
        if mpar_form.is_valid():
            mpar_form.save()
            messages.success(request, "Teacher added successfully.")
            return redirect("teacher_list")
    else:
        mpar_form = TeacherForm()

    return render(
        request,
        "teacher/teacher_form.html",
        {"mpar_form": mpar_form, "mpar_title": "Add Teacher"},
    )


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

    return render(
        request,
        "teacher/teacher_form.html",
        {"mpar_form": mpar_form, "mpar_title": "Update Teacher"},
    )


def teacher_delete(request, mpar_pk):
    mpar_teacher = get_object_or_404(Teacher, pk=mpar_pk)
    if request.method == "POST":
        mpar_teacher.delete()
        messages.success(request, "Teacher deleted successfully.")
        return redirect("teacher_list")

    return render(
        request,
        "teacher/teacher_confirm_delete.html",
        {"mpar_teacher": mpar_teacher},
    )
