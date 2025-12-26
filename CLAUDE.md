# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**FIDO (Food Initiative Deployment Opportunity)** - Django web application for a food waste reduction initiative. The application collects user information (name, address, phone number), their business affiliation, and whether they can contribute to the food waste reduction initiative. All data is stored in a PostgreSQL database.

## Development Environment

- Python virtual environment: `.venv/`
- IDE: PyCharm (configuration in `.idea/`)
- Database: PostgreSQL
- Framework: Django

## Setup

```bash
# Activate virtual environment
source .venv/bin/activate  # macOS/Linux
# .venv\Scripts\activate    # Windows

# Install dependencies
pip install -r requirements.txt

# Database setup (PostgreSQL must be running)
python manage.py migrate

# Create superuser for admin access
python manage.py createsuperuser

# Run development server
python manage.py runserver
```
3

## Common Commands

```bash
# Run development server
python manage.py runserver

# Create/apply migrations
python manage.py makemigrations
python manage.py migrate

# Run tests
python manage.py test

# Run specific test
python manage.py test fido.tests.TestClassName.test_method_name

# Access Django shell
python manage.py shell

# Collect static files
python manage.py collectstatic

# Access admin interface
# Navigate to http://127.0.0.1:8000/admin/
```

## Architecture

### Django Project Structure
- Main Django project contains settings and URL routing
- FIDO app handles the food waste initiative form and data collection

### Data Model
The application centers around a participant registration model with fields:
- User contact information (name, address, phone)
- Business association
- Contribution status (boolean indicating willingness to contribute)

### Key Components
- **Forms**: Django form for collecting participant data with validation
- **Views**: Form view handling GET (display form) and POST (process submission)
- **Models**: PostgreSQL-backed model with appropriate field types and constraints
- **Templates**: HTML form with Django template tags for rendering and CSRF protection

### Database Configuration
PostgreSQL connection configured in `settings.py`:
- Database name, user, password, host, and port
- Uses `psycopg2` or `psycopg2-binary` adapter