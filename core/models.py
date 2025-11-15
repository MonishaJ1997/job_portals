from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

# Job Seeker Profile
class JobSeekerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return self.user.username

# Employer Profile
class EmployerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return self.company_name

# Job Posting
class Job(models.Model):
    employer = models.ForeignKey(EmployerProfile, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=100)
    posted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# Application
class Application(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    seeker = models.ForeignKey(JobSeekerProfile, on_delete=models.CASCADE)
    applied_at = models.DateTimeField(auto_now_add=True)
    shortlisted = models.BooleanField(default=False)
    interview_date = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.seeker.user.username} applied for {self.job.title}"