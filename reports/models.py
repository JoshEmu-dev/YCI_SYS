from django.db import models
from django.conf import settings


class Report(models.Model):

    REPORT_TYPES = [
        ('Student', 'Student Report'),
        ('Result', 'Result Report'),
        ('Performance', 'Performance Report'),
    ]

    report_type = models.CharField(
        max_length=30,
        choices=REPORT_TYPES
    )

    generated_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    generated_on = models.DateTimeField(
        auto_now_add=True
    )

    file = models.FileField(
        upload_to='reports/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.report_type