from django.db import migrations, models


def seed(apps, schema_editor):
    Task = apps.get_model("tasks", "Task")
    Task.objects.bulk_create([
        Task(title="Open the menu on this row"),
        Task(title="Add a task with the New task button"),
        Task(title="Read the Alloy CSS docs", done=True),
    ])


class Migration(migrations.Migration):
    initial = True
    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Task",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=200)),
                ("done", models.BooleanField(default=False)),
            ],
            options={"ordering": ["id"]},
        ),
        migrations.RunPython(seed, migrations.RunPython.noop),
    ]
