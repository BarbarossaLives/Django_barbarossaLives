from django.shortcuts import render
from blog.models import Post
from projects.models import ProjectUpdate

def home(request):
    latest_posts = Post.objects.filter(is_published=True)[:3]
    latest_updates = ProjectUpdate.objects.select_related('project')[:3]
    return render(request, 'core/home.html', {
        'latest_posts': latest_posts,
        'latest_updates': latest_updates
    })
