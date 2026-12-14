from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        ("students", "0004_teacher"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[],
            state_operations=[
                migrations.CreateModel(
                    name="Teacher",
                    fields=[
                        ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                        ("mpar_teacher_id", models.CharField(max_length=20, unique=True)),
                        ("mpar_name", models.CharField(max_length=100)),
                        ("mpar_age", models.IntegerField()),
                        ("mpar_email", models.EmailField(blank=True, default="", max_length=254)),
                        ("mpar_contact_number", models.CharField(blank=True, default="", max_length=20)),
                        ("mpar_department", models.CharField(max_length=100)),
                        ("mpar_specialization", models.CharField(max_length=100)),
                        ("mpar_status", models.CharField(choices=[("Active", "Active"), ("On Leave", "On Leave"), ("Inactive", "Inactive")], default="Active", max_length=20)),
                    ],
                    options={
                        "db_table": "students_teacher",
                        "ordering": ["mpar_name"],
                    },
                ),
            ],
        ),
    ]
