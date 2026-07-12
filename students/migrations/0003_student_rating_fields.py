# Generated manually for rating system feature

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('students', '0002_student_photo'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='student',
            name='bad_grade',
        ),
        migrations.AddField(
            model_name='student',
            name='bad_grades_count',
            field=models.PositiveIntegerField(default=0, verbose_name='Кількість поганих оцінок'),
        ),
        migrations.AddField(
            model_name='student',
            name='remarks_count',
            field=models.PositiveIntegerField(default=0, verbose_name='Кількість зауважень'),
        ),
        migrations.AlterModelOptions(
            name='student',
            options={'ordering': ['-created_at']},
        ),
    ]
