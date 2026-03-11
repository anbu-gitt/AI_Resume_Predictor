def extract_skills(text):
    
    skills_list = [
        "python",
        "django",
        "machine learning",
        "sql",
        "html",
        "css",
        "javascript",
        "git",
        "java",
        "c++",
        "data analysis",
        "deep learning",
        "pandas",
        "numpy",
        "tensorflow",
        "react",
        "nodejs"
    ]

    text = text.lower()

    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return found_skills