from django.db import models
from django.utils.text import slugify

class Project(models.Model):
    name        = models.CharField(max_length=180)
    slug        = models.SlugField(unique=True, blank=True)
    summary     = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to='projects/', blank=True, null=True)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)
    is_active   = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)[:50]
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

class ProjectUpdate(models.Model):
    project     = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='updates')
    title       = models.CharField(max_length=180)
    content     = models.TextField(blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.project.name} • {self.title}"
