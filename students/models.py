
import re

from django.db import models


SPLIT_PATTERN = re.compile(r'[,\n]+')


class Student(models.Model):
    name = models.CharField(max_length=100)
    student_class = models.CharField(max_length=50)
    reason = models.TextField()
    debt = models.BooleanField(default=False, blank=True, verbose_name="Борг")
    bad_grades = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Погані оцінки",
        help_text="Напиши самі оцінки через кому, напр.: 2, 3, 2",
    )
    remarks = models.TextField(
        blank=True,
        verbose_name="Зауваження",
        help_text="Опиши зауваження через кому або з нового рядка",
    )
    photo = models.ImageField(upload_to="students/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name

    @staticmethod
    def _split_items(text):
        if not text:
            return []
        return [item.strip() for item in SPLIT_PATTERN.split(text) if item.strip()]

    @property
    def bad_grades_list(self):
        """Список окремих поганих оцінок, введених вручну."""
        return self._split_items(self.bad_grades)

    @property
    def remarks_list(self):
        """Список окремих зауважень, введених вручну."""
        return self._split_items(self.remarks)

    @property
    def bad_grades_count(self):
        return len(self.bad_grades_list)

    @property
    def remarks_count(self):
        return len(self.remarks_list)

    @property
    def penalty_points(self):
        """Сумарна кількість поганих оцінок і зауважень."""
        return self.bad_grades_count + self.remarks_count

    @property
    def rating_score(self):
        """Рейтинг учня від 0 до 100.
        Чим менше поганих оцінок і зауважень, тим вищий рейтинг."""
        score = 100 - (self.bad_grades_count * 5 + self.remarks_count * 3)
        return max(score, 0)
