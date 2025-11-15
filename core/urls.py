from django.urls import path
from . import views
from core.views import user_logout


urlpatterns = [
    path('', views.home, name='home'),
    path('register/seeker/', views.register_seeker, name='register_seeker'),
    path('register/employer/', views.register_employer, name='register_employer'),
    path('login/', views.user_login, name='login'),
    path('jobseeker/dashboard/', views.jobseeker_dashboard, name='jobseeker_dashboard'),
    path('employer/dashboard/', views.employer_dashboard, name='employer_dashboard'),
    path('post-job/', views.post_job, name='post_job'),
    path('shortlist/<int:app_id>/', views.shortlist_applicant, name='shortlist_applicant'),
    path('schedule/<int:app_id>/', views.schedule_interview, name='schedule_interview'),
    path('logout/', user_logout, name='logout'),
    path('apply/<int:job_id>/', views.apply_job, name='apply_job'),


]
