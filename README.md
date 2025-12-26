# FIDO - Food Initiative Deployment Opportunity

A Django web application for managing food waste reduction initiative registrations. This application allows businesses and individuals to register their participation in food waste reduction programs.

## Features

- **Participant Registration**: Collect participant information including name, email, phone, address, and business details
- **Email Field**: Optional email field for future communications
- **Phone Validation**: International phone number format validation
- **Contributor Tracking**: Track which participants can contribute to the initiative
- **Admin Interface**: Enhanced Django admin with import/export functionality
- **Data Export**: Export participant data to CSV/Excel formats
- **Search & Filter**: Advanced search and filtering capabilities
- **Participant List**: Paginated list view for registered participants
- **Security**: Environment variable configuration for sensitive data
- **Comprehensive Testing**: Full test coverage for models, forms, and views
- **Error Handling**: Custom 404 and 500 error pages

## Technology Stack

- **Framework**: Django 5.2.8
- **Database**: PostgreSQL (production) / SQLite (development)
- **Frontend**: Bootstrap 5.3.0
- **Python**: 3.x

## Prerequisites

- Python 3.8 or higher
- PostgreSQL (optional, for production)
- pip (Python package manager)

## Installation

### 1. Clone the Repository

```bash
cd /path/to/PythonProject6
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Virtual Environment

**macOS/Linux:**
```bash
source .venv/bin/activate
```

**Windows:**
```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Environment Configuration

Copy the example environment file and configure it:

```bash
cp .env.example .env
```

Edit `.env` and set your configuration:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3
```

### 6. Database Setup

Run migrations to create the database schema:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Superuser

Create an admin account:

```bash
python manage.py createsuperuser
```

Follow the prompts to set username, email, and password.

### 8. Run Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Usage

### Participant Registration

Visit the home page to register participants:
- Navigate to `http://127.0.0.1:8000/`
- Fill out the registration form
- Submit to save participant information

### Admin Interface

Access the admin panel at `http://127.0.0.1:8000/admin/`:
- View all participants
- Export data to CSV/Excel
- Perform bulk actions
- Search and filter participants

### Participant List

View all participants (requires login):
- Navigate to `http://127.0.0.1:8000/participants/`
- Search by name, business, or email
- Filter by contributor status
- View paginated results

## Database Configuration

### Development (SQLite)

Default configuration uses SQLite. No additional setup required.

### Production (PostgreSQL)

1. Install PostgreSQL
2. Create database:
```sql
CREATE DATABASE fido_db;
CREATE USER fido_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE fido_db TO fido_user;
```

3. Update `.env`:
```env
DB_ENGINE=django.db.backends.postgresql
DB_NAME=fido_db
DB_USER=fido_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

4. Run migrations:
```bash
python manage.py migrate
```

## Testing

Run the comprehensive test suite:

```bash
# Run all tests
python manage.py test

# Run specific test class
python manage.py test fido.tests.ParticipantModelTest

# Run with verbose output
python manage.py test --verbosity=2

# Run with coverage (if coverage.py is installed)
coverage run --source='.' manage.py test
coverage report
```

### Test Coverage

The application includes tests for:
- Model creation and validation
- Form validation and cleaning
- View GET/POST requests
- Admin registration
- Phone number validation
- Email validation
- Required field enforcement

## Project Structure

```
PythonProject6/
├── fido/                       # Main Django app
│   ├── migrations/            # Database migrations
│   ├── templates/             # HTML templates
│   │   ├── fido/
│   │   │   ├── base.html     # Base template
│   │   │   ├── registration.html
│   │   │   ├── success.html
│   │   │   └── participant_list.html
│   │   ├── 404.html          # Custom 404 page
│   │   └── 500.html          # Custom 500 page
│   ├── admin.py              # Admin configuration
│   ├── forms.py              # Form definitions
│   ├── models.py             # Data models
│   ├── tests.py              # Test cases
│   ├── urls.py               # URL routing
│   └── views.py              # View functions
├── food_initiative/           # Django project settings
│   ├── settings.py           # Project settings
│   ├── urls.py               # Main URL configuration
│   └── wsgi.py               # WSGI configuration
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
├── .env.example              # Example environment variables
├── .gitignore                # Git ignore rules
├── CLAUDE.md                 # Claude Code instructions
└── README.md                 # This file
```

## Models

### Participant Model

Fields:
- `name` (CharField): Participant's full name
- `email` (EmailField): Contact email (optional)
- `phone_number` (CharField): Phone number with validation
- `address` (TextField): Complete address
- `business_name` (CharField): Associated business
- `can_contribute` (BooleanField): Contribution status
- `created_at` (DateTimeField): Registration timestamp
- `updated_at` (DateTimeField): Last update timestamp

Database Indexes:
- Name (for searching)
- Business name (for filtering)
- Contribution status (for filtering)
- Created date (for ordering)

## Security Features

- CSRF protection enabled
- XSS protection headers
- Content type nosniffing
- Clickjacking protection
- Environment variable configuration
- Secure cookie settings (production)
- SQL injection protection (Django ORM)
- Password validation

## Deployment

### Production Checklist

1. Set `DEBUG=False` in `.env`
2. Configure `ALLOWED_HOSTS` with your domain
3. Set strong `SECRET_KEY`
4. Use PostgreSQL database
5. Configure static files:
   ```bash
   python manage.py collectstatic
   ```
6. Set up proper logging
7. Use HTTPS (set `SECURE_SSL_REDIRECT=True`)
8. Configure email backend for notifications

### Using Gunicorn

```bash
gunicorn food_initiative.wsgi:application --bind 0.0.0.0:8000
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write/update tests
5. Ensure tests pass
6. Submit a pull request

## Troubleshooting

### Common Issues

**Import Error for decouple**:
```bash
pip install python-decouple
```

**Database Migration Issues**:
```bash
python manage.py makemigrations
python manage.py migrate --run-syncdb
```

**Static Files Not Loading**:
```bash
python manage.py collectstatic
```

**Permission Denied on participant list**:
- Ensure you're logged in as a staff user
- Visit `/admin/` first to authenticate

## License

This project is developed for food waste reduction initiatives.

## Support

For issues and questions:
- Check the Django documentation: https://docs.djangoproject.com/
- Review CLAUDE.md for project-specific guidance
- Check the logs in `logs/django_errors.log`

## Changelog

### Version 1.0
- Initial release
- Participant registration
- Admin interface with export
- Comprehensive validation
- Full test coverage
- Security enhancements
- Environment variable configuration
