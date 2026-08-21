from django.contrib import admin
from .models import Achievement


@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "student",
        "achievement_type",
        "verification_status",
        "created_at",
    )

    list_filter = (
        "achievement_type",
        "verification_status",
    )

    search_fields = (
        "title",
        "student__username",
        "organization",
    )

    filter_horizontal = (
        "skills",
    )