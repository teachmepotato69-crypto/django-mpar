from django.contrib import admin
from .models import Student, Teacher


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "mpar_student_id", "mpar_name", "mpar_age",
        "mpar_course", "mpar_year_level", "mpar_email",
    )
    search_fields = ("mpar_student_id", "mpar_name", "mpar_course")


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = (
        "mpar_teacher_id", "mpar_name", "mpar_department",
        "mpar_specialization", "mpar_status", "mpar_email",
    )
    list_filter = ("mpar_department", "mpar_status")
    search_fields = ("mpar_teacher_id", "mpar_name", "mpar_department", "mpar_specialization")
