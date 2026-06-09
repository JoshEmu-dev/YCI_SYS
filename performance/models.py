from django.db import models
from students.models import Student
from semesters.models import Semester

class Performance(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    semester = models.ForeignKey(
        Semester,
        on_delete=models.CASCADE
    )

    total_marks = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=0
    )

    average = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    gpa = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        default=0
    )

    grade = models.CharField(
        max_length=5,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.student.full_name} - {self.semester}"