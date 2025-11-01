from django.shortcuts import render, get_object_or_404
from django.db.models import Count
from .models import Project

def project_list(request):
    projects = (
        Project.objects
        .filter(is_active=True)
        .annotate(update_count=Count('updates'))
        .order_by('-updated_at')
    )
    return render(request, 'projects/list.html', {'projects': projects})

def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug, is_active=True)
    updates = project.updates.all().order_by('-created_at')  # newest first
    return render(request, 'projects/detail.html', {'project': project, 'updates': updates})
