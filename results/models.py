from django.db import models
from django.core.exceptions import ValidationError

from students.models import Student
from semesters.models import Semester
from course_unit.models import Course


class Result(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course_unit = models.ForeignKey(Course,on_delete=models.CASCADE)
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE)

    coursework1 = models.FloatField(default=0)
    coursework2 = models.FloatField(default=0)
    coursework3 = models.FloatField(default=0)
    coursework4 = models.FloatField(default=0)

    test = models.FloatField(default=0)
    exam = models.FloatField(default=0)

    total_coursework = models.FloatField(blank=True, null=True)
    total = models.FloatField(blank=True, null=True)

    grade = models.CharField(max_length=2, blank=True)
    gpa = models.FloatField(blank=True, null=True)

    remark = models.CharField(max_length=20, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def coursework(self):
        return round(self.total_coursework or 0, 1)

    # ADD IT HERE
    def clean(self):

        for mark in [
            self.coursework1,
            self.coursework2,
            self.coursework3,
            self.coursework4
        ]:

            if mark < 0 or mark > 15:
                raise ValidationError(
                    "Each coursework mark must be between 0 and 15."
                )

        if self.test < 0 or self.test > 15:
            raise ValidationError(
                "Test mark must be between 0 and 15."
            )

        if self.exam < 0 or self.exam > 70:
            raise ValidationError(
                "Exam mark must be between 0 and 70."
            )
    @staticmethod
    def calculate_grade(total):

        if total >= 90:
            return "A+", 5.0
        elif total >= 80:
            return "A", 4.5
        elif total >= 75:
            return "B+", 4.0
        elif total >= 70:
            return "B", 3.5
        elif total >= 60:
            return "C+", 3.0
        elif total >= 55:
            return "D+", 2.5
        elif total >= 50:
            return "E", 2.0

        return "F", 0.0

    def save(self, *args, **kwargs):

        self.clean()

        # Average coursework out of 15
        self.total_coursework = (
            self.coursework1 +
            self.coursework2 +
            self.coursework3 +
            self.coursework4
        ) / 4

        # Final mark out of 100
        self.total = (
            self.total_coursework +
            self.test +
            self.exam
        )

        self.grade, self.gpa = self.calculate_grade(
            self.total
        )

        self.remark = (
            "PASS"
            if self.total >= 50
            else "FAIL"
        )

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student} - {self.course_unit}"

    class Meta:

        unique_together = (
            'student',
            'course_unit',
            'semester'
        )

        ordering = ['-id']

        verbose_name = "Result"
        verbose_name_plural = "Results"

