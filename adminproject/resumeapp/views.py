from django.shortcuts import render
from .models import Resume
from .skill_matcher import extract_skills

import PyPDF2
from io import BytesIO

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from django.shortcuts import render, redirect, get_object_or_404


# Extract text from PDF

def extract_text(uploaded_file):

    text = ""

    try:
        uploaded_file.seek(0)

        reader = PyPDF2.PdfReader(BytesIO(uploaded_file.read()))

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text

    except Exception as e:
        print("PDF Read Error:", e)

    return text



# Resume Matching


def match_resume(resume_text, job_desc):

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform([resume_text, job_desc])

    similarity = cosine_similarity(vectors[0], vectors[1])

    return similarity[0][0]



# Upload Resume
def upload_resume(request):
    
    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        job_desc = request.POST.get("job_desc")
        resume_file = request.FILES.get("resume")

        resume_text = extract_text(resume_file)

        print("Resume Text Length:", len(resume_text))

        
        if len(resume_text.strip()) == 0:
            return render(request, "upload.html", {
                "error": "Please upload a valid resume (PDF with readable text)."
            })

        skills = extract_skills(resume_text)

        score = match_resume(resume_text, job_desc)
        score = round(score * 100, 2)

        Resume.objects.create(
            name=name,
            email=email,
            resume_file=resume_file,
            score=score,
            skills=", ".join(skills)
        )

        return render(request, "upload.html", { 
            "score": score,
            "skills": skills
        })

    return render(request, "upload.html")


# Results Page

def results(request):

    candidates = Resume.objects.all().order_by("-score")

    return render(request, "results.html", {
        "candidates": candidates
    })
    
    
# Delete Resume


def delete_resume(request, id):

    resume = get_object_or_404(Resume, id=id)

    resume.delete()

    return redirect("results")    