#!/bin/bash
# ─────────────────────────────────────────────
# AI Portfolio - Quick Setup Script
# Run this once from the project root directory
# ─────────────────────────────────────────────

echo "📦 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "🗄️  Running migrations..."
python manage.py makemigrations
python manage.py migrate

echo ""
echo "📂 Loading sample project data..."
python manage.py loaddata portfolio/fixtures/initial_data.json

echo ""
echo "📁 Collecting static files..."
python manage.py collectstatic --noinput

echo ""
echo "👤 Create your admin superuser:"
python manage.py createsuperuser

echo ""
echo "✅ Setup complete!"
echo ""
echo "▶️  Start the dev server:"
echo "    python manage.py runserver"
echo ""
echo "🌐 Then open: http://127.0.0.1:8000"
echo "🔧 Admin panel: http://127.0.0.1:8000/admin"
