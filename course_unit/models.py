from django.db import models


class Course(models.Model):
    code = models.CharField(max_length=20, unique=True)
    course_name = models.CharField(max_length=200)
    credit_units = models.IntegerField()

    def __str__(self):
        return f"{self.code} - {self.course_name}"