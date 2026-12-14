from django import forms

from ..models import Teacher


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
