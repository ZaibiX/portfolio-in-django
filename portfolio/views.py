# core/views.py
from django.shortcuts import render
from bio.models import Bio
from education.models import Education
from skills.models import Skill
from projects.models import Project

def home(request):
    # Fetch the first bio entry, and all objects for the rest
    context = {
        'bio': Bio.objects.first(),
        'educations': Education.objects.all(),
        'skills': Skill.objects.all(),
        'projects': Project.objects.all(),
    }
    return render(request, 'index.html', context)