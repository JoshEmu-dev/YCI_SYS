from django.db import models
from academic_year.models import AcademicYear


class Semester(models.Model):

    SEMESTER_CHOICES = (
        ('Semester I', 'Semester I'),
        ('Semester II', 'Semester II'),
        ('Semester III', 'Semester III'),
    )

    name = models.CharField(
        max_length=20,
        choices=SEMESTER_CHOICES
    )

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.name} - {self.academic_year}"