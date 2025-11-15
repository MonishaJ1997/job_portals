from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from .forms import (
    JobSeekerRegisterForm, ResumeUploadForm,
    EmployerRegisterForm, EmployerProfileForm,
    JobForm
)
from .models import Job, JobSeekerProfile, EmployerProfile, Application

# -----------------------
# Home page (list all jobs)
# -----------------------
def home(request):
    jobs = Job.objects.all()
    return render(request, 'home.html', {'jobs': jobs})

# -----------------------
# Job Seeker Registration
# -----------------------
def register_seeker(request):
    if request.method == 'POST':
        form = JobSeekerRegisterForm(request.POST)
        profile_form = ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid() and profile_form.is_valid():
            user = form.save()
            user.set_password(user.password)
            user.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            login(request, user)
            return redirect('jobseeker_dashboard')
    else:
        form = JobSeekerRegisterForm()
        profile_form = ResumeUploadForm()
    return render(request, 'register.html', {
        'form': form,
        'profile_form': profile_form,
        'user_type': 'Job Seeker'
    })

# -----------------------
# Employer Registration
# -----------------------
def register_employer(request):
    if request.method == 'POST':
        form = EmployerRegisterForm(request.POST)
        profile_form = EmployerProfileForm(request.POST)
        if form.is_valid() and profile_form.is_valid():
            user = form.save()
            user.set_password(user.password)
            user.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            login(request, user)
            return redirect('employer_dashboard')
    else:
        form = EmployerRegisterForm()
        profile_form = EmployerProfileForm()
    return render(request, 'register.html', {
        'form': form,
        'profile_form': profile_form,
        'user_type': 'Employer'
    })

# -----------------------
# Login
# -----------------------
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            if hasattr(user, 'jobseekerprofile'):
                return redirect('jobseeker_dashboard')
            elif hasattr(user, 'employerprofile'):
                return redirect('employer_dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')

# -----------------------
# Job Seeker Dashboard
# -----------------------
@login_required
def jobseeker_dashboard(request):
    seeker = request.user.jobseekerprofile
    applications = seeker.application_set.all()
    return render(request, 'jobseeker_dashboard.html', {'applications': applications})

# -----------------------
# Employer Dashboard
# -----------------------
@login_required
def employer_dashboard(request):
    employer = request.user.employerprofile
    jobs = Job.objects.filter(employer=employer)
    return render(request, 'employer_dashboard.html', {'jobs': jobs})

# -----------------------
# Post a Job
# -----------------------
@login_required
def post_job(request):
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.employer = request.user.employerprofile
            job.save()
            return redirect('employer_dashboard')
    else:
        form = JobForm()
    return render(request, 'post_job.html', {'form': form})

# -----------------------
# Shortlist an Applicant
# -----------------------
@login_required
def shortlist_applicant(request, app_id):
    application = get_object_or_404(Application, id=app_id)
    application.shortlisted = True
    application.save()
    return redirect('employer_dashboard')

# -----------------------
# Schedule Interview
# -----------------------
@login_required
def schedule_interview(request, app_id):
    application = get_object_or_404(Application, id=app_id)
    if request.method == 'POST':
        date = request.POST['interview_date']
        application.interview_date = date
        application.save()
        return redirect('employer_dashboard')
    return render(request, 'schedule_interview.html', {'application': application})

from django.contrib.auth import logout
from django.shortcuts import redirect, render

def user_logout(request):
    logout(request)
    return render(request, "logout.html")

@login_required
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    # only job seekers can apply
    if not hasattr(request.user, 'jobseekerprofile'):
        return redirect('login')

    seeker = request.user.jobseekerprofile

    # Prevent duplicate applications
    exists = Application.objects.filter(job=job, seeker=seeker).exists()
    if exists:
        return render(request, 'apply_done.html', {
            'message': 'You have already applied for this job.'
        })

    # Create new application
    Application.objects.create(
        job=job,
        seeker=seeker,
        shortlisted=False
    )

    return render(request, 'apply_done.html', {
        'message': 'Application submitted successfully!'
    })
