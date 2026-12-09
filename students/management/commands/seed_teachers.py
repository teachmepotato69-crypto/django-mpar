from django.core.management.base import BaseCommand
from students.models import Teacher


class Command(BaseCommand):
    help = "Insert or refresh 10 sample teacher rows (safe to run more than once)."

    def handle(self, *args, **options):
        mpar_rows = [
            ("TCH-0001", "Maria Santos", 38, "maria.santos@example.com", "09180000001", "College of Computing", "Web Development", "Active"),
            ("TCH-0002", "Juan Dela Cruz", 42, "juan.delacruz@example.com", "09180000002", "College of Engineering", "Civil Engineering", "Active"),
            ("TCH-0003", "Ana Reyes", 35, "ana.reyes@example.com", "09180000003", "College of Education", "Mathematics", "Active"),
            ("TCH-0004", "Mark Garcia", 45, "mark.garcia@example.com", "09180000004", "College of Business", "Management", "On Leave"),
            ("TCH-0005", "Rina Flores", 33, "rina.flores@example.com", "09180000005", "College of Computing", "Database Systems", "Active"),
        ]
        mpar_added = 0
        for mpar_tid, mpar_name, mpar_age, mpar_email, mpar_phone, mpar_department, mpar_specialization, mpar_status in mpar_rows:
            mpar_obj, mpar_created = Teacher.objects.update_or_create(
                mpar_teacher_id=mpar_tid,
                defaults={
                    "mpar_name": mpar_name,
                    "mpar_age": mpar_age,
                    "mpar_email": mpar_email,
                    "mpar_contact_number": mpar_phone,
                    "mpar_department": mpar_department,
                    "mpar_specialization": mpar_specialization,
                    "mpar_status": mpar_status,
                },
            )
            mpar_added += int(mpar_created)
        self.stdout.write(self.style.SUCCESS(f"Added {mpar_added} new teacher(s). Total: {Teacher.objects.count()}"))
