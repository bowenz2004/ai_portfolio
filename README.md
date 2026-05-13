# AI Portfolio Website — Django

A professional portfolio site showcasing your AI/ML coursework projects.

## Quick Start (< 5 minutes)

```bash
# 1. Open the project folder in VS Code terminal
cd ai_portfolio

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Mac/Linux
# venv\Scripts\activate         # Windows

# 3. Run the setup script (installs deps, migrates, loads data, creates admin)
bash setup.sh

# 4. Start the server
python manage.py runserver
```

Then open **http://127.0.0.1:8000** in your browser.

---

## What's Included

| Page | URL | Description |
|------|-----|-------------|
| Home | `/` | Hero, featured projects, skills preview |
| About | `/about/` | Bio, what you build, experience timeline |
| Projects | `/projects/` | All 6 projects with category filter |
| Project Detail | `/projects/<id>/` | Full detail page per project |
| Skills | `/skills/` | Skill bars by category |
| Resume | `/resume/` | Printable resume layout |
| Contact | `/contact/` | Contact form |
| Admin | `/admin/` | Django admin to manage all content |

---

## Customizing Your Content

### 1. Update your name and info
Edit `templates/base.html` — replace `YourName` in the navbar and footer.

### 2. Update project details
Go to **http://127.0.0.1:8000/admin** and click **Projects**.
All 6 required projects are pre-loaded. Edit each one with:
- Your actual descriptions and reflections
- Screenshot images
- GitHub / demo links

### 3. Update About page
Edit `templates/portfolio/about.html` with your real name, bio, and contact info.

### 4. Update skills
Admin → **Skills** — adjust proficiency percentages to match your actual level.

### 5. Add experience
Admin → **Experiences** — add any jobs, internships, or relevant experience.

---

## Deploying to Render

1. Push your code to GitHub
2. Go to [render.com](https://render.com) → New → Web Service
3. Connect your repo
4. Set:
   - **Build Command:** `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
   - **Start Command:** `gunicorn ai_portfolio.wsgi:application`
5. Add environment variable: `SECRET_KEY` = (generate a new random key)
6. Set `DEBUG=False` in settings for production

---

## Project Structure

```
ai_portfolio/
├── ai_portfolio/          # Django project config
│   ├── settings.py
│   └── urls.py
├── portfolio/             # Main app
│   ├── models.py          # Project, Skill, Experience models
│   ├── views.py           # All page views
│   ├── urls.py            # App URL routes
│   ├── admin.py           # Admin panel config
│   └── fixtures/
│       └── initial_data.json  # Pre-loaded project data
├── templates/             # HTML templates
│   ├── base.html
│   └── portfolio/
│       ├── home.html
│       ├── about.html
│       ├── projects.html
│       ├── project_detail.html
│       ├── skills.html
│       ├── resume.html
│       ├── contact.html
│       └── login.html
├── static/
│   ├── css/style.css
│   └── js/main.js
├── manage.py
├── requirements.txt
└── setup.sh
```
