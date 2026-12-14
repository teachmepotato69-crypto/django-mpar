from django.contrib import admin

from ..models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "mpar_student_id", "mpar_name", "mpar_age",
        "mpar_course", "mpar_year_level", "mpar_email",
    )
    search_fields = ("mpar_student_id", "mpar_name", "mpar_course")
