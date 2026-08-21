from django.db import models
from django.contrib.auth.models import User
from skills.models import Skill


class Achievement(models.Model):

    ACHIEVEMENT_TYPES = [
        ('certificate', 'Certificate'),
        ('project', 'Project'),
        ('competition', 'Competition'),
        ('course', 'Course'),
        ('hackathon', 'Hackathon'),
    ]

    VERIFICATION_STATUS = [
        ('pending', 'Pending'),
        ('verified', 'Verified'),
        ('rejected', 'Rejected'),
    ]

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='achievements'
    )

    title = models.CharField(
        max_length=255
    )

    achievement_type = models.CharField(
        max_length=30,
        choices=ACHIEVEMENT_TYPES
    )

    organization = models.CharField(
        max_length=255,
        blank=True
    )

    description = models.TextField(
        blank=True
    )

    certificate_id = models.CharField(
        max_length=255,
        blank=True
    )

    proof = models.FileField(
        upload_to='achievements/',
        blank=True,
        null=True
    )

    skills = models.ManyToManyField(
        Skill,
        blank=True
    )

    verification_status = models.CharField(
        max_length=20,
        choices=VERIFICATION_STATUS,
        default='pending'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.title} - {self.student.username}"