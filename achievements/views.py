from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Achievement
from skills.models import Skill


@login_required
def achievement_list(request):

    achievements = Achievement.objects.filter(
        student=request.user
    ).order_by("-created_at")

    return render(
        request,
        "achievements/achievement_list.html",
        {
            "achievements": achievements
        }
    )


@login_required
def achievement_create(request):

    skills = Skill.objects.all()

    if request.method == "POST":

        title = request.POST.get("title")
        achievement_type = request.POST.get("achievement_type")
        organization = request.POST.get("organization")
        description = request.POST.get("description")
        certificate_id = request.POST.get("certificate_id")

        proof = request.FILES.get("proof")

        achievement = Achievement.objects.create(
            student=request.user,
            title=title,
            achievement_type=achievement_type,
            organization=organization,
            description=description,
            certificate_id=certificate_id,
            proof=proof
        )

        # Get selected skills
        selected_skills = request.POST.getlist("skills")

        if selected_skills:
            achievement.skills.set(selected_skills)

        messages.success(
            request,
            "Achievement added successfully!"
        )

        return redirect("achievement_list")

    return render(
        request,
        "achievements/achievement_form.html",
        {
            "skills": skills
        }
    )


@login_required
def achievement_detail(request, pk):

    achievement = get_object_or_404(
        Achievement,
        pk=pk,
        student=request.user
    )

    return render(
        request,
        "achievements/achievement_detail.html",
        {
            "achievement": achievement
        }
    )