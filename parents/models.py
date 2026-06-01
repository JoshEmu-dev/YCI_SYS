from django.db import models
from accounts.models import User
from students.models import Student


class Parent(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    phone = models.CharField(max_length=20)

    relationship = models.CharField(max_length=50)

    def __str__(self):
        return self.user.get_full_name()