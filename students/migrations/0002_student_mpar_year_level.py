from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("students", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="student",
            name="mpar_year_level",
            field=models.CharField(default="1st Year", max_length=20),
        ),
    ]
