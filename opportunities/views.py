from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404

from .models import Opportunity
from achievements.models import Achievement


@login_required
def opportunity_list(request):

    opportunities = Opportunity.objects.filter(
        is_active=True
    )

    # Get all skills from the student's achievements
    student_achievements = Achievement.objects.filter(
        student=request.user,
        verification_status="verified"
    ).prefetch_related("skills")

    student_skills = set()

    for achievement in student_achievements:

        for skill in achievement.skills.all():

            student_skills.add(skill)


    opportunity_data = []

    for opportunity in opportunities:

        required_skills = set(
            opportunity.required_skills.all()
        )

        preferred_skills = set(
            opportunity.preferred_skills.all()
        )

        all_required_skills = required_skills.union(
            preferred_skills
        )


        matching_skills = student_skills.intersection(
            all_required_skills
        )

        missing_skills = required_skills.difference(
            student_skills
        )


        # Calculate match score
        if all_required_skills:

            match_score = int(
                (len(matching_skills) /
                 len(all_required_skills))
                * 100
            )

        else:

            match_score = 0


        opportunity_data.append({

            "opportunity": opportunity,

            "match_score": match_score,

            "matching_skills": matching_skills,

            "missing_skills": missing_skills,

        })


    # Highest match first
    opportunity_data.sort(
        key=lambda x: x["match_score"],
        reverse=True
    )


    return render(
        request,
        "opportunities/opportunity_list.html",
        {
            "opportunity_data": opportunity_data
        }
    )


@login_required
def opportunity_detail(request, pk):

    opportunity = get_object_or_404(
        Opportunity,
        pk=pk,
        is_active=True
    )


    student_achievements = Achievement.objects.filter(
        student=request.user,
        verification_status="verified"
    ).prefetch_related("skills")


    student_skills = set()

    # Evidence dictionary
    skill_evidence = {}


    for achievement in student_achievements:

        for skill in achievement.skills.all():

            student_skills.add(skill)


            if skill not in skill_evidence:

                skill_evidence[skill] = []


            skill_evidence[skill].append(
                achievement
            )


    required_skills = set(
        opportunity.required_skills.all()
    )

    preferred_skills = set(
        opportunity.preferred_skills.all()
    )


    all_required_skills = required_skills.union(
        preferred_skills
    )


    matching_skills = student_skills.intersection(
        all_required_skills
    )


    missing_skills = required_skills.difference(
        student_skills
    )


    if all_required_skills:

        match_score = int(
            (len(matching_skills) /
             len(all_required_skills))
            * 100
        )

    else:

        match_score = 0


    return render(
        request,
        "opportunities/opportunity_detail.html",
        {

            "opportunity": opportunity,

            "match_score": match_score,

            "matching_skills": matching_skills,

            "missing_skills": missing_skills,

            "skill_evidence": skill_evidence,

        }
    )