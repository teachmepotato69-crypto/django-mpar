from django.test import TestCase
from django.urls import reverse
from .models import Student
from teacher.models import Teacher


def mpar_make_student(**kwargs):
    mpar_data = dict(
        mpar_student_id="2024-0001", mpar_name="Alex", mpar_age=20,
        mpar_course="BSIT", mpar_year_level="1st Year",
    )
    mpar_data.update(kwargs)
    return Student.objects.create(**mpar_data)


def mpar_make_teacher(**kwargs):
    mpar_data = dict(
        mpar_teacher_id="TCH-0001", mpar_name="Liza Cruz", mpar_age=35,
        mpar_email="liza@example.com", mpar_contact_number="09180000001",
        mpar_department="College of Computing", mpar_specialization="Web Development",
        mpar_status="Active",
    )
    mpar_data.update(kwargs)
    return Teacher.objects.create(**mpar_data)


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


class TeacherCrudTests(TestCase):
    def setUp(self):
        self.mpar_teacher = mpar_make_teacher()

    def test_read(self):
        self.assertContains(self.client.get(reverse("teacher_list")), "Liza Cruz")

    def test_create(self):
        mpar_response = self.client.post(reverse("teacher_create"), {
            "mpar_teacher_id": "TCH-0002", "mpar_name": "Marco Santos", "mpar_age": 40,
            "mpar_email": "marco@example.com", "mpar_contact_number": "09180000002",
            "mpar_department": "College of Engineering", "mpar_specialization": "Networks",
            "mpar_status": "Active",
        })
        self.assertRedirects(mpar_response, reverse("teacher_list"))
        self.assertTrue(Teacher.objects.filter(mpar_teacher_id="TCH-0002").exists())

    def test_duplicate_id_rejected(self):
        mpar_response = self.client.post(reverse("teacher_create"), {
            "mpar_teacher_id": "TCH-0001", "mpar_name": "Duplicate", "mpar_age": 30,
            "mpar_department": "Education", "mpar_specialization": "Mathematics",
            "mpar_status": "Active",
        })
        self.assertContains(mpar_response, "already registered")

    def test_update(self):
        mpar_url = reverse("teacher_update", args=[self.mpar_teacher.pk])
        self.client.post(mpar_url, {
            "mpar_teacher_id": "TCH-0001", "mpar_name": "Liza Cruz", "mpar_age": 36,
            "mpar_email": "liza@example.com", "mpar_contact_number": "09180000001",
            "mpar_department": "College of Computing", "mpar_specialization": "Mobile Development",
            "mpar_status": "On Leave",
        })
        self.mpar_teacher.refresh_from_db()
        self.assertEqual(self.mpar_teacher.mpar_specialization, "Mobile Development")

    def test_delete_needs_post(self):
        mpar_url = reverse("teacher_delete", args=[self.mpar_teacher.pk])
        self.client.get(mpar_url)
        self.assertEqual(Teacher.objects.count(), 1)
        self.client.post(mpar_url)
        self.assertEqual(Teacher.objects.count(), 0)
