from django.db import models
from lecturers.models import Lecturer
from semesters.models import Semester


class Subject(models.Model):

    code = models.CharField(max_length=20, unique=True)

    name = models.CharField(max_length=200)

    lecturer = models.ForeignKey(
        Lecturer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    name = models.CharField(
        max_length=200
    )

    credit_units = models.IntegerField()

    semester = models.ForeignKey(
        Semester,
        on_delete=models.CASCADE
    )

    lecturer = models.ForeignKey(
        Lecturer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.code} - {self.name}"