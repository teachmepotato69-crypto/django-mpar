from django import forms
from .models import Student, Teacher


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = [
            "mpar_student_id",
            "mpar_name",
            "mpar_age",
            "mpar_email",
            "mpar_contact_number",
            "mpar_course",
            "mpar_year_level",
        ]
        labels = {
            "mpar_student_id": "Student ID",
            "mpar_name": "Full name",
            "mpar_age": "Age",
            "mpar_email": "Email",
            "mpar_contact_number": "Contact number",
            "mpar_course": "Course",
            "mpar_year_level": "Year level",
        }

    def clean_mpar_age(self):
        mpar_age = self.cleaned_data["mpar_age"]
        if mpar_age < 15 or mpar_age > 100:
            raise forms.ValidationError("Age must be between 15 and 100.")
        return mpar_age

    def clean_mpar_student_id(self):
        mpar_student_id = self.cleaned_data["mpar_student_id"]
        mpar_existing = Student.objects.filter(mpar_student_id=mpar_student_id)
        if self.instance.pk:
            mpar_existing = mpar_existing.exclude(pk=self.instance.pk)
        if mpar_existing.exists():
            raise forms.ValidationError("This student ID is already registered.")
        return mpar_student_id


class TeacherForm(forms.ModelForm):

    class Meta:
        model = Teacher
        fields = [
            "mpar_teacher_id",
            "mpar_name",
            "mpar_age",
            "mpar_email",
            "mpar_contact_number",
            "mpar_department",
            "mpar_specialization",
            "mpar_status",
        ]
        labels = {
            "mpar_teacher_id": "Employee ID",
            "mpar_name": "Full name",
            "mpar_age": "Age",
            "mpar_email": "Email",
            "mpar_contact_number": "Contact number",
            "mpar_department": "Department",
            "mpar_specialization": "Specialization",
            "mpar_status": "Status",
        }

    def clean_mpar_age(self):
        mpar_age = self.cleaned_data["mpar_age"]
        if mpar_age < 18 or mpar_age > 100:
            raise forms.ValidationError("Age must be between 18 and 100.")
        return mpar_age

    def clean_mpar_teacher_id(self):
        mpar_teacher_id = self.cleaned_data["mpar_teacher_id"]
        mpar_existing = Teacher.objects.filter(mpar_teacher_id=mpar_teacher_id)
        if self.instance.pk:
            mpar_existing = mpar_existing.exclude(pk=self.instance.pk)
        if mpar_existing.exists():
            raise forms.ValidationError("This employee ID is already registered.")
        return mpar_teacher_id
