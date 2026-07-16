from src.utils import clean_skills


def explain_match(student_name, job_title, student_skills, job_skills):
    student = set(clean_skills(student_skills))
    job = set(clean_skills(job_skills))

    matched = student.intersection(job)
    missing = job.difference(student)

    score = 0
    if len(job) > 0:
        score = round((len(matched) / len(job)) * 100, 2)

    print("=" * 50)
    print("MATCH EXPLANATION")
    print("=" * 50)
    print(f"Student : {student_name}")
    print(f"Job     : {job_title}")
    print(f"Score   : {score}%")
    print(f"Matched Skills : {list(matched)}")
    print(f"Missing Skills : {list(missing)}")