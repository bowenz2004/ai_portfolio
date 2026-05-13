from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import redirect
from .models import Project, Skill, Experience


def home(request):
    featured_projects = Project.objects.all()[:3]
    skills = Skill.objects.all()
    context = {
        'featured_projects': featured_projects,
        'skills': skills,
        'page': 'home',
    }
    return render(request, 'portfolio/home.html', context)


def about(request):
    experiences = Experience.objects.all()
    context = {
        'experiences': experiences,
        'page': 'about',
    }
    return render(request, 'portfolio/about.html', context)


def projects(request):
    category = request.GET.get('category', '')
    all_projects = Project.objects.all()
    if category:
        all_projects = all_projects.filter(category=category)
    categories = Project.CATEGORY_CHOICES
    context = {
        'projects': all_projects,
        'categories': categories,
        'selected_category': category,
        'page': 'projects',
    }
    return render(request, 'portfolio/projects.html', context)


def project_detail(request, pk):
    project = get_object_or_404(Project, pk=pk)
    other_projects = Project.objects.exclude(pk=pk)[:3]
    context = {
        'project': project,
        'other_projects': other_projects,
        'page': 'projects',
    }
    return render(request, 'portfolio/project_detail.html', context)


def skills(request):
    skill_categories = {}
    for skill in Skill.objects.all():
        cat_label = dict(Skill.CATEGORY_CHOICES).get(skill.category, skill.category)
        if cat_label not in skill_categories:
            skill_categories[cat_label] = []
        skill_categories[cat_label].append(skill)
    context = {
        'skill_categories': skill_categories,
        'page': 'skills',
    }
    return render(request, 'portfolio/skills.html', context)


def resume(request):
    experiences = Experience.objects.all()
    skill_categories = {}
    for skill in Skill.objects.all():
        cat_label = dict(Skill.CATEGORY_CHOICES).get(skill.category, skill.category)
        if cat_label not in skill_categories:
            skill_categories[cat_label] = []
        skill_categories[cat_label].append(skill)
    context = {
        'experiences': experiences,
        'skill_categories': skill_categories,
        'page': 'resume',
    }
    return render(request, 'portfolio/resume.html', context)


def contact(request):
    submitted = False
    if request.method == 'POST':
        submitted = True
    context = {
        'submitted': submitted,
        'page': 'contact',
    }
    return render(request, 'portfolio/contact.html', context)
