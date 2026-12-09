from django.core.management.base import BaseCommand
from students.models import Student


class Command(BaseCommand):
    help = "Insert or refresh 10 sample student rows (safe to run more than once)."

    def handle(self, *args, **options):
        mpar_rows = [
            ("23-SC-0001", "Juan Dela Cruz", 20, "BSIT", "3rd Year", "juan.delacruz@example.com", "09170000001"),
            ("23-SC-0002", "Maria Santos", 21, "BSIT", "3rd Year", "maria.santos@example.com", "09170000002"),
            ("23-SC-0003", "Jose Reyes", 19, "BSCS", "2nd Year", "jose.reyes@example.com", "09170000003"),
            ("23-SC-0004", "Ana Garcia", 20, "BSHM", "3rd Year", "ana.garcia@example.com", "09170000004"),
            ("23-SC-0005", "Mark Villanueva", 22, "BSIT", "4th Year", "mark.villanueva@example.com", "09170000005"),
            ("23-SC-0006", "Angela Ramos", 19, "BSBA", "2nd Year", "angela.ramos@example.com", "09170000006"),
            ("23-SC-0007", "Paolo Mendoza", 21, "BSCS", "3rd Year", "paolo.mendoza@example.com", "09170000007"),
            ("23-SC-0008", "Katrina Bautista", 20, "BSHM", "2nd Year", "katrina.bautista@example.com", "09170000008"),
            ("23-SC-0009", "Daniel Aquino", 23, "BSIT", "4th Year", "daniel.aquino@example.com", "09170000009"),
            ("23-SC-0010", "Bianca Flores", 19, "BSBA", "1st Year", "bianca.flores@example.com", "09170000010"),
        ]
        mpar_added = 0
        for mpar_sid, mpar_name, mpar_age, mpar_course, mpar_year, mpar_email, mpar_phone in mpar_rows:
            mpar_obj, mpar_created = Student.objects.update_or_create(
                mpar_student_id=mpar_sid,
                defaults={
                    "mpar_name": mpar_name,
                    "mpar_age": mpar_age,
                    "mpar_course": mpar_course,
                    "mpar_year_level": mpar_year,
                    "mpar_email": mpar_email,
                    "mpar_contact_number": mpar_phone,
                },
            )
            mpar_added += int(mpar_created)
        self.stdout.write(self.style.SUCCESS(f"Added {mpar_added} new student(s). Total: {Student.objects.count()}"))
