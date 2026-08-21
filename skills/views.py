from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from achievements.models import Achievement


@login_required
def skill_passport(request):

    verified_achievements = Achievement.objects.filter(
        student=request.user,
        verification_status="verified"
    ).prefetch_related("skills")

    skill_data = {}

    for achievement in verified_achievements:

        for skill in achievement.skills.all():

            if skill.id not in skill_data:

                skill_data[skill.id] = {
                    "skill": skill,
                    "count": 0,
                    "evidence": []
                }

            skill_data[skill.id]["count"] += 1

            skill_data[skill.id]["evidence"].append(
                achievement
            )


    passport_skills = []


    for data in skill_data.values():

        count = data["count"]

        if count >= 5:

            level = "Advanced"
            percentage = 100

        elif count >= 3:

            level = "Intermediate"
            percentage = 70

        else:

            level = "Foundation"
            percentage = 35


        passport_skills.append({

            "skill": data["skill"],

            "count": count,

            "evidence": data["evidence"],

            "level": level,

            "percentage": percentage,

        })


    total_skills = len(passport_skills)

    total_achievements = Achievement.objects.filter(
        student=request.user
    ).count()


    return render(
        request,
        "skills/skill_passport.html",
        {

            "passport_skills": passport_skills,

            "verified_achievements":
                verified_achievements,

            "total_skills":
                total_skills,

            "total_achievements":
                total_achievements,

        }
    )