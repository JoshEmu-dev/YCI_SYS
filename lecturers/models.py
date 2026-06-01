from django.db import models
from accounts.models import User


class Lecturer(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    department = models.CharField(max_length=100)

    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.user.get_full_name()