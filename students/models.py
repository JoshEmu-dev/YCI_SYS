from django.db import models
from accounts.models import User
from datetime import datetime
from subjects.models import Subject



class Student(models.Model):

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

    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
    ]

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    date_of_birth = models.DateField()

    programme = models.CharField(
        max_length=100
    )

    year_of_study = models.PositiveIntegerField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )
    subjects = models.ManyToManyField(
        Subject,
        blank=True,
        related_name='students'
    )

    class Meta:
        ordering = ["reg_no"]

    def __str__(self):
        return f"{self.reg_no} - {self.first_name} {self.last_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def save(self, *args, **kwargs):

        if not self.reg_no:

            year = datetime.now().year

            last_student = Student.objects.order_by(
                "-id"
            ).first()

            if last_student:

                try:
                    last_number = int(
                        last_student.reg_no.split("/")[-1]
                    )

                    new_number = last_number + 1

                except Exception:
                    new_number = 1

            else:
                new_number = 1

            self.reg_no = (
                f"YCI/{year}/{new_number:03d}"
            )

        super().save(*args, **kwargs)

