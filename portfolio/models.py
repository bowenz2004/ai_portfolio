from django.db import models


class Project(models.Model):
    CATEGORY_CHOICES = [
        ('chatbot', 'Chatbot'),
        ('agent', 'Agent Workflow'),
        ('langchain', 'LangChain'),
        ('media', 'Media AI'),
        ('ml', 'Machine Learning'),
        ('web', 'Web Development'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=200)
    summary = models.CharField(max_length=300, help_text="One-sentence summary")
    description = models.TextField(help_text="Full project description")
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='other')
    tools_used = models.TextField(help_text="Comma-separated list of tools/technologies")
    key_features = models.TextField(blank=True, help_text="Bullet points of key features")
    business_problem = models.TextField(blank=True, help_text="What problem does this solve?")
    your_role = models.TextField(blank=True, help_text="Your role and contribution")
    challenges = models.TextField(blank=True, help_text="Biggest challenge faced")
    lessons_learned = models.TextField(blank=True, help_text="What you learned")
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    github_link = models.URLField(blank=True, null=True)
    demo_link = models.URLField(blank=True, null=True)
    order = models.PositiveIntegerField(default=0, help_text="Display order (lower = first)")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title

    def get_tools_list(self):
        return [t.strip() for t in self.tools_used.split(',') if t.strip()]

    def get_features_list(self):
        return [f.strip() for f in self.key_features.split('\n') if f.strip()]


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('language', 'Programming Language'),
        ('framework', 'Framework / Library'),
        ('ai', 'AI / ML Tool'),
        ('database', 'Database'),
        ('devops', 'DevOps / Cloud'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='other')
    proficiency = models.PositiveIntegerField(default=80, help_text="0-100 percentage")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['category', 'order', 'name']

    def __str__(self):
        return self.name


class Experience(models.Model):
    title = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    location = models.CharField(max_length=200, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True, help_text="Leave blank if current")
    is_current = models.BooleanField(default=False)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.title} at {self.company}"
