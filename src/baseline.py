from src.utils import clean_skills


def calculate_match(student_skills, job_skills):
    """
    Calculate baseline skill-overlap match score.
    """

    # Edge Case 1: Empty student skills
    if not student_skills:
        return 0, set()

    # Edge Case 2: Empty job skills
    if not job_skills:
        return 0, set()

    student = set(clean_skills(student_skills))
    job = set(clean_skills(job_skills))

    # Edge Case 3: No required skills
    if len(job) == 0:
        return 0, set()

    matched = student.intersection(job)

    score = (len(matched) / len(job)) * 100

    return round(score, 2), matched