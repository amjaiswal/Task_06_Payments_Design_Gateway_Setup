def clean_skills(skill_text):
    """
    Convert skill string into a cleaned list.
    """

    if not isinstance(skill_text, str):
        return []

    skills = [
        skill.strip().lower()
        for skill in skill_text.split(",")
        if skill.strip()
    ]

    return list(set(skills))