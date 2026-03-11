from django.db import models

class Resume(models.Model):

    name = models.CharField(max_length=200)
    email = models.EmailField()

    resume_file = models.FileField(upload_to='resumes/')

    score = models.FloatField(null=True)

    skills = models.TextField(null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name