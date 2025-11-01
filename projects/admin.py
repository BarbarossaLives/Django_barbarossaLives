from django.contrib import admin
from .models import Project, ProjectUpdate

class ProjectUpdateInline(admin.TabularInline):
    model = ProjectUpdate
    extra = 1

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name','is_active','updated_at')
    inlines = [ProjectUpdateInline]
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name','summary')

admin.site.register(ProjectUpdate)
