# Generated manually: free-text bad grades / remarks, optional debt

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('students', '0003_student_rating_fields'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='student',
            name='bad_grades_count',
        ),
        migrations.RemoveField(
            model_name='student',
            name='remarks_count',
        ),
        migrations.AddField(
            model_name='student',
            name='bad_grades',
            field=models.CharField(blank=True, max_length=255, verbose_name='Погані оцінки'),
        ),
        migrations.AddField(
            model_name='student',
            name='remarks',
            field=models.TextField(blank=True, verbose_name='Зауваження'),
        ),
        migrations.AlterField(
            model_name='student',
            name='debt',
            field=models.BooleanField(blank=True, default=False, verbose_name='Борг'),
        ),
    ]
