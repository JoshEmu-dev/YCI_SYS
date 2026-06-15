from datetime import datetime

from django.db import models
from django.core.validators import RegexValidator

from accounts.models import User
from course_unit.models import Course
from academic_year.models import AcademicYear
from semesters.models import Semester


phone_validator = RegexValidator(
    regex=r'^\+\d{10,15}$',
    message='Phone number must start with + country code and contain 10-15 digits.'
)


class Programme(models.Model):

    LEVEL_CHOICES = [
        ('Certificate', 'Certificate'),
        ('Diploma', 'Diploma'),
        ('Degree', 'Degree'),
    ]

    name = models.CharField(max_length=100)

    level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES
    )

    duration_years = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.name} ({self.level})"


class Intake(models.Model):

    name = models.CharField(
        max_length=50,
        unique=True
    )

    def __str__(self):
        return self.name


class Student(models.Model):

    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="student",
        null=True,
        blank=True
    )

    reg_no = models.CharField(
        max_length=30,
        unique=True,
        blank=True
    )

    first_name = models.CharField(
        max_length=100
    )

    last_name = models.CharField(
        max_length=100
    )

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    date_of_birth = models.DateField()

    email = models.EmailField(
        unique=True,
        null=True,
        blank=True
    )

    phone_number = models.CharField(
        max_length=15,
        validators=[phone_validator],
        blank=True,
        null=True
    )

    intake = models.ForeignKey(
        Intake,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    programme = models.ForeignKey(
        Programme,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    semester = models.ForeignKey(
        Semester,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    year_of_study = models.PositiveIntegerField()

    course_unit = models.ForeignKey(
        Course,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def save(self, *args, **kwargs):

        if not self.reg_no:

            year = datetime.now().year

            last_student = Student.objects.order_by('id').last()

            if last_student:
                next_id = last_student.id + 1
            else:
                next_id = 1

            self.reg_no = f"YCI/{year}/{next_id:04d}"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.reg_no} - {self.first_name} {self.last_name}"

    class Meta:
        ordering = ['reg_no']
        verbose_name = "Student"
        verbose_name_plural = "Students"