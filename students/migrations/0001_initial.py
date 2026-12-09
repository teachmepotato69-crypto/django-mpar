from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Student",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("mpar_student_id", models.CharField(max_length=20)),
                ("mpar_name", models.CharField(max_length=100)),
                ("mpar_age", models.IntegerField()),
                ("mpar_course", models.CharField(max_length=100)),
            ],
            options={
                "ordering": ["mpar_name"],
            },
        ),
    ]
