from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from achievements.models import Achievement
from opportunities.models import Opportunity


def home(request):

    return render(
        request,
        "core/home.html"
    )


@login_required
def dashboard(request):

    # All achievements of current user
    achievements = Achievement.objects.filter(
        student=request.user
    ).prefetch_related("skills")

    total_achievements = achievements.count()

    verified_achievements = achievements.filter(
        verification_status="verified"
    )

    pending_achievements = achievements.filter(
        verification_status="pending"
    ).count()

    # Collect verified skills
    verified_skills = set()

    for achievement in verified_achievements:

        for skill in achievement.skills.all():

            verified_skills.add(skill)

    total_skills = len(verified_skills)

    # Get active opportunities
    opportunities = Opportunity.objects.filter(
        is_active=True
    )

    recommended_opportunities = []

    for opportunity in opportunities:

        required_skills = set(
            opportunity.required_skills.all()
        )

        preferred_skills = set(
            opportunity.preferred_skills.all()
        )

        all_skills = required_skills.union(
            preferred_skills
        )

        matching_skills = verified_skills.intersection(
            all_skills
        )

        if all_skills:

            match_score = int(
                (
                    len(matching_skills)
                    / len(all_skills)
                ) * 100
            )

        else:

            match_score = 0

        recommended_opportunities.append({

            "opportunity": opportunity,

            "match_score": match_score,

            "matching_skills": matching_skills,

        })

    # Best opportunities first
    recommended_opportunities.sort(
        key=lambda item: item["match_score"],
        reverse=True
    )

    return render(
        request,
        "core/dashboard.html",
        {
            "total_achievements": total_achievements,

            "verified_achievements":
                verified_achievements.count(),

            "pending_achievements":
                pending_achievements,

            "total_skills":
                total_skills,

            "recommended_opportunities":
                recommended_opportunities[:3],
        }
    )