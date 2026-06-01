from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    USER_TYPES = (
        ('ADMIN', 'Admin'),
        ('LECTURER', 'Lecturer'),
        ('STUDENT', 'Student'),
        ('PARENT', 'Parent'),
    )

    user_type = models.CharField(
        max_length=20,
        choices=USER_TYPES,
        default='STUDENT'
    )

    def __str__(self):
        return f"{self.username} ({self.user_type})"