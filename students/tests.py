from django.test import TestCase
from django.urls import reverse
from .models import Student


def mpar_make_student(**kwargs):
    mpar_data = dict(
        mpar_student_id="2024-0001", mpar_name="Alex", mpar_age=20,
        mpar_course="BSIT", mpar_year_level="1st Year",
    )
    mpar_data.update(kwargs)
    return Student.objects.create(**mpar_data)


class StudentCrudTests(TestCase):
    def setUp(self):
        self.mpar_student = mpar_make_student()

    def test_read(self):
        self.assertContains(self.client.get(reverse("student_list")), "Alex")

    def test_create(self):
        mpar_response = self.client.post(reverse("student_create"), {
            "mpar_student_id": "2024-0002", "mpar_name": "Bea", "mpar_age": 19,
            "mpar_email": "bea@example.com", "mpar_contact_number": "",
            "mpar_course": "BSCS", "mpar_year_level": "2nd Year",
        })
        self.assertRedirects(mpar_response, reverse("student_list"))
        self.assertTrue(Student.objects.filter(mpar_student_id="2024-0002").exists())

    def test_duplicate_id_rejected(self):
        mpar_response = self.client.post(reverse("student_create"), {
            "mpar_student_id": "2024-0001", "mpar_name": "Dup", "mpar_age": 19,
            "mpar_course": "BSCS", "mpar_year_level": "2nd Year",
        })
        self.assertContains(mpar_response, "already registered")

    def test_invalid_age_rejected(self):
        mpar_response = self.client.post(reverse("student_create"), {
            "mpar_student_id": "2024-0009", "mpar_name": "Old", "mpar_age": 5,
            "mpar_course": "BSCS", "mpar_year_level": "2nd Year",
        })
        self.assertContains(mpar_response, "Age must be between")

    def test_update(self):
        mpar_url = reverse("student_update", args=[self.mpar_student.pk])
        self.client.post(mpar_url, {
            "mpar_student_id": "2024-0001", "mpar_name": "Alex", "mpar_age": 20,
            "mpar_course": "BSCS", "mpar_year_level": "1st Year",
        })
        self.mpar_student.refresh_from_db()
        self.assertEqual(self.mpar_student.mpar_course, "BSCS")

    def test_delete_needs_post(self):
        mpar_url = reverse("student_delete", args=[self.mpar_student.pk])
        self.client.get(mpar_url)
        self.assertEqual(Student.objects.count(), 1)
        self.client.post(mpar_url)
        self.assertEqual(Student.objects.count(), 0)
