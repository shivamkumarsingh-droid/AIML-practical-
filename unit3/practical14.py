courses = {
    "AI": ["python", "machine learning", "math"],
    "Web Development": ["html", "css", "javascript"],
    "Data Science": ["python", "statistics", "data"],
    "Cyber Security": ["networking", "security", "linux"]
}

interests = ["python", "machine learning", "math"]

print("Recommended Courses:")

for course, skills in courses.items():

    score = 0

    for skill in interests:
        if skill in skills:
            score += 1

    if score > 0:
        print(course, "- Match Score:", score)
