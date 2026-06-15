from django.db import models


class AcademicYear(models.Model):

    year = models.CharField(
        max_length=20,
        unique=True
    )

    active = models.BooleanField(default=False)

    def __str__(self):
        return self.year

