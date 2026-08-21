from django.db import models

from skills.models import Skill


class TeamProject(models.Model):

    title = models.CharField(
        max_length=255
    )

    description = models.TextField()

    required_skills = models.ManyToManyField(
        Skill
    )

    team_size = models.PositiveIntegerField(
        default=6
    )

    def __str__(self):

        return self.title