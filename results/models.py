from django.db import models
from students.models import Student
from subjects.models import Subject
from semesters.models import Semester
from performance.models import Performance
from django.db.models import Avg, Sum


class Result(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    semester = models.ForeignKey(
        Semester,
        on_delete=models.CASCADE
    )

    coursework = models.FloatField(default=0)
    test = models.FloatField(default=0)
    exam = models.FloatField(default=0)

    total = models.FloatField(
        blank=True,
        null=True
    )

    grade = models.CharField(
        max_length=2,
        blank=True
    )

    gpa = models.FloatField(
        blank=True,
        null=True
    )

    remark = models.CharField(
        max_length=20,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=[
            ('Pending', 'Pending'),
            ('Approved', 'Approved'),
        ],
        default='Pending'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def save(self, *args, **kwargs):

        self.total = (
            self.coursework +
            self.test +
            self.exam
        )

        if self.total >= 90:
            self.grade = 'A+'
            self.gpa = 5.0

        elif self.total >= 80:
            self.grade = 'A'
            self.gpa = 4.5

        elif self.total >= 75:
            self.grade = 'B+'
            self.gpa = 4.0

        elif self.total >= 70:
            self.grade = 'B'
            self.gpa = 3.5

        elif self.total >= 60:
            self.grade = 'C+'
            self.gpa = 3.0

        elif self.total >= 55:
            self.grade = 'D+'
            self.gpa = 2.5

        elif self.total >= 50:
            self.grade = 'E'
            self.gpa = 2.0

        else:
            self.grade = 'F'
            self.gpa = 0.0

        self.remark = (
            "PASS"
            if self.total >= 50
            else "FAIL"
        )

        super().save(*args, **kwargs)

        student_results = Result.objects.filter(
            student=self.student,
            semester=self.semester
        )

        total_marks = student_results.aggregate(
            Sum('total')
        )['total__sum'] or 0

        average = student_results.aggregate(
            Avg('total')
        )['total__avg'] or 0

        gpa = student_results.aggregate(
            Avg('gpa')
        )['gpa__avg'] or 0

        if average >= 90:
            grade = "A+"
        elif average >= 80:
            grade = "A"
        elif average >= 75:
            grade = "B+"
        elif average >= 70:
            grade = "B"
        elif average >= 60:
            grade = "C+"
        elif average >= 55:
            grade = "D+"
        elif average >= 50:
            grade = "E"
        else:
            grade = "F"

        Performance.objects.update_or_create(
            student=self.student,
            semester=self.semester,
            defaults={
                'total_marks': total_marks,
                'average': average,
                'gpa': gpa,
                'grade': grade,
            }
        )

    def __str__(self):
        return f"{self.student} - {self.subject}"

    class Meta:

        unique_together = (
            'student',
            'subject',
            'semester'
        )

        ordering = ['-id']

        verbose_name = "Result"

        verbose_name_plural = "Results"