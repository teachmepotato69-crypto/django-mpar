from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        ("students", "0004_teacher"),
        ("teachers", "0001_initial"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[],
            state_operations=[migrations.DeleteModel(name="Teacher")],
        ),
    ]
