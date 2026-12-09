from django.db import models

mpar_year_level_choices = [
    ("1st Year", "1st Year"),
    ("2nd Year", "2nd Year"),
    ("3rd Year", "3rd Year"),
    ("4th Year", "4th Year"),
]

teacher_status_choices = [
    ("Active", "Active"),
    ("On Leave", "On Leave"),
    ("Inactive", "Inactive"),
]


class Student(models.Model):
    mpar_student_id = models.CharField(max_length=20, unique=True)
    mpar_name = models.CharField(max_length=100)
    mpar_age = models.IntegerField()
    mpar_course = models.CharField(max_length=100)
    mpar_year_level = models.CharField(
        max_length=20, choices=mpar_year_level_choices, default="1st Year"
    )
    mpar_email = models.EmailField(blank=True, default="")
    mpar_contact_number = models.CharField(max_length=20, blank=True, default="")

    class Meta:
        ordering = ["mpar_name"]

    def __str__(self):
        return f"{self.mpar_student_id} - {self.mpar_name}"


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

    def __str__(self):
        return f"{self.mpar_teacher_id} - {self.mpar_name}"
