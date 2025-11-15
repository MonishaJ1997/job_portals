from django.contrib import admin
from .models import JobSeekerProfile, EmployerProfile, Job, Application

# Register models only once
admin.site.register(JobSeekerProfile)
admin.site.register(EmployerProfile)
admin.site.register(Job)
admin.site.register(Application)
