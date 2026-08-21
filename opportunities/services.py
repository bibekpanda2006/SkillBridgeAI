from achievements.models import Achievement


def get_verified_skill_evidence(student):

    achievements = Achievement.objects.filter(
        student=student,
        verification_status='verified'
    ).prefetch_related('skills')

    skill_evidence = {}

    for achievement in achievements:

        for skill in achievement.skills.all():

            if skill.name not in skill_evidence:

                skill_evidence[skill.name] = []

            skill_evidence[skill.name].append(
                achievement
            )

    return skill_evidence


def calculate_match(student, opportunity):

    skill_evidence = get_verified_skill_evidence(
        student
    )

    student_skills = set(
        skill_evidence.keys()
    )

    required_skills = set(
        opportunity.required_skills.values_list(
            'name',
            flat=True
        )
    )

    preferred_skills = set(
        opportunity.preferred_skills.values_list(
            'name',
            flat=True
        )
    )

    matched_required = (
        student_skills &
        required_skills
    )

    missing_required = (
        required_skills -
        student_skills
    )

    matched_preferred = (
        student_skills &
        preferred_skills
    )

    if required_skills:

        score = (
            len(matched_required)
            /
            len(required_skills)
        ) * 100

    else:

        score = 0

    return {

        'score': round(score, 2),

        'matched_required':
            sorted(matched_required),

        'missing_required':
            sorted(missing_required),

        'matched_preferred':
            sorted(matched_preferred),

        'skill_evidence':
            skill_evidence,

    }