from django.db import models


teacher_status_choices = [
    ("Active", "Active"),
    ("On Leave", "On Leave"),
    ("Inactive", "Inactive"),
]


class Teacher(models.Model):
    mpar_teacher_id = models.CharField(max_length=20, unique=True)
    mpar_name = models.CharField(max_length=100)
    mpar_age = models.IntegerField()
    mpar_email = models.EmailField(blank=True, default="")
    mpar_contact_number = models.CharField(max_length=20, blank=True, default="")
    mpar_department = models.CharField(max_length=100)
    mpar_specialization = models.CharField(max_length=100)
    mpar_status = models.CharField(
        max_length=20, choices=teacher_status_choices, default="Active"
    )

    class Meta:
        ordering = ["mpar_name"]
        # Keep the table created by students.0004_teacher so existing rows remain available.
        db_table = "students_teacher"

    def __str__(self):
        return f"{self.mpar_teacher_id} - {self.mpar_name}"
