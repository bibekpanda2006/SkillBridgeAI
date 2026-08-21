from django.db import models
from django.contrib.auth.models import User


class StudentProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    college = models.CharField(
    max_length=200,
    blank=True
)

    branch = models.CharField(
    max_length=100,
    blank=True
)

    year = models.PositiveIntegerField(
    null=True,
    blank=True
)

    career_interest = models.CharField(
        max_length=200,
        blank=True
    )

    bio = models.TextField(
        blank=True
    )

    def __str__(self):
        return self.user.username