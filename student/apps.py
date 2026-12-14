from django.apps import AppConfig


class StudentConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "student"
    # Keep the existing students migration history and database table names.
    label = "students"
