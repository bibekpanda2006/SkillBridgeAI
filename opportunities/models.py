from django.db import models
from skills.models import Skill


class Opportunity(models.Model):

    title = models.CharField(
        max_length=255
    )

    company = models.CharField(
        max_length=255
    )

    description = models.TextField()

    location = models.CharField(
        max_length=255,
        blank=True
    )

    required_skills = models.ManyToManyField(
        Skill,
        related_name='required_for_opportunities'
    )

    preferred_skills = models.ManyToManyField(
        Skill,
        blank=True,
        related_name='preferred_for_opportunities'
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.title} - {self.company}"