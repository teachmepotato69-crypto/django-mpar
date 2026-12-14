from django.apps import AppConfig


class TeacherConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "teacher"
    # Keep the existing teachers migration history and database table names.
    label = "teachers"
