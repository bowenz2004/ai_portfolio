from django.contrib import admin
from .models import Project, Skill, Experience


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'order', 'created_at']
    list_filter = ['category']
    search_fields = ['title', 'summary', 'description']
    list_editable = ['order']
    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'summary', 'category', 'order', 'image')
        }),
        ('Content', {
            'fields': ('description', 'business_problem', 'tools_used', 'key_features', 'your_role')
        }),
        ('Reflection', {
            'fields': ('challenges', 'lessons_learned')
        }),
        ('Links', {
            'fields': ('github_link', 'demo_link')
        }),
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency', 'order']
    list_filter = ['category']
    list_editable = ['proficiency', 'order']


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'start_date', 'is_current']
    list_filter = ['is_current']
