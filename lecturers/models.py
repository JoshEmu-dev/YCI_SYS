from django.db import models
from accounts.models import User


class Lecturer(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="lecturer",
        null=True,
        blank=True
    )

    staff_id = models.CharField(
        max_length=20,
        unique=True,
        blank=True
    )

    first_name = models.CharField(
        max_length=100
    )

    last_name = models.CharField(
        max_length=100
    )

    email = models.EmailField(
        unique=True
    )

    phone_number = models.CharField(
        max_length=20
    )

    department = models.CharField(
        max_length=100
    )

    qualification = models.CharField(
        max_length=100
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["first_name", "last_name"]

    def save(self, *args, **kwargs):

        if not self.staff_id:

            last_lecturer = Lecturer.objects.order_by("-id").first()

            if (
                last_lecturer
                and last_lecturer.staff_id
            ):
                try:
                    last_number = int(
                        last_lecturer.staff_id.split("-")[-1]
                    )
                    next_number = last_number + 1

                except ValueError:
                    next_number = 1

            else:
                next_number = 1

            self.staff_id = (
                f"YCI-LEC-{next_number:03d}"
            )

        super().save(*args, **kwargs)

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return f"{self.staff_id} - {self.full_name}"