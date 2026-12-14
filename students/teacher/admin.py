from django.contrib import admin

from ..models import Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = (
        "mpar_teacher_id", "mpar_name", "mpar_department",
        "mpar_specialization", "mpar_status", "mpar_email",
    )
    list_filter = ("mpar_department", "mpar_status")
    search_fields = (
        "mpar_teacher_id", "mpar_name", "mpar_department", "mpar_specialization"
    )
