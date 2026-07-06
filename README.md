# Seagrass Project - Deployment & Setup Guide

A comprehensive Django-based project for marine ecosystem monitoring and analysis with multiple specialized modules for data analysis and reporting.

## Project Overview

The Seagrass project consists of the following modules:
- **Admin (ad_min)**: Central administration panel for user management and project approval/rejection
- **AquaForge (aquaforge)**: First module for marine environment data collection and analysis
- **StressEval (stresseval)**: Second module for stress testing and durability evaluation
- **BioMonitor (bio_monitor)**: Third module for biological monitoring
- **EcoReport (eco_report)**: Fourth module for environmental impact reports

## System Requirements

- Python 3.11+
- MySQL 5.7+ (or compatible MariaDB)
- Virtual Environment (recommended)

## Installation Steps

### 1. Clone/Navigate to Project Directory
```bash
cd "c:\Users\sson7\Desktop\ALL files\MCA final project\seagrass"
```

### 2. Activate Virtual Environment
```bash
# Windows (PowerShell)
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
& ".\virtualenv\Scripts\Activate.ps1"

# Windows (Command Prompt)
virtualenv\Scripts\activate.bat

# Linux/Mac
source virtualenv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Database

**MySQL Setup:**
```sql
CREATE DATABASE seagrass;
CREATE USER 'seagrass_user'@'localhost' IDENTIFIED BY 'your_secure_password';
GRANT ALL PRIVILEGES ON seagrass.* TO 'seagrass_user'@'localhost';
FLUSH PRIVILEGES;
```

**Update settings.py:**
Edit `seagrass_project/settings.py` and update database credentials:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'seagrass',
        'USER': 'seagrass_user',
        'PASSWORD': 'your_secure_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 5. Apply Migrations
```bash
python manage.py migrate
```

### 6. Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```

### 7. Collect Static Files
```bash
python manage.py collectstatic --noinput
```

## Running the Application

### Development Server
```bash
python manage.py runserver
```
Access the application at `http://127.0.0.1:8000/`

### Production Deployment

For production environments:

1. Set `DEBUG = False` in `settings.py`
2. Add your domain to `ALLOWED_HOSTS`
3. Generate a strong `SECRET_KEY`
4. Use a production WSGI server (Gunicorn, uWSGI)
5. Set up HTTPS/SSL certificates
6. Configure proper database backups

**Example with Gunicorn:**
```bash
pip install gunicorn
gunicorn seagrass_project.wsgi:application --bind 0.0.0.0:8000
```

## Key Features

### Security Features
- **Custom Password Validation**: Enforces strong password requirements
- **Security Headers**: Implements industry-standard security headers
- **Rate Limiting**: Protects against brute-force attacks
- **Encryption**: Twofish and Crypto encryption for sensitive data
- **Audit Logging**: Tracks all security-related events
- **Input Validation**: Validates all user inputs and file uploads
- **CSRF Protection**: Django's built-in CSRF token protection

### Authentication & Authorization
- User registration and login system
- Email-based user verification
- Role-based access control
- Admin approval/rejection workflow

### Data Processing
- Encryption/decryption of sensitive project data
- Multi-stage data processing pipeline
- File upload and processing capabilities
- PDF report generation

### Monitoring & Analytics
- Real-time project status tracking
- Module completion status
- Performance metrics and analytics
- Comprehensive logging system

## Admin Panel Access

After creating a superuser, access the Django admin panel:
```
http://127.0.0.1:8000/admin/
```

### Admin Panel Features
- User management (registration, approval, rejection)
- Project management (CRUD operations)
- Module status tracking
- Data encryption/decryption controls
- Report generation
- Security monitoring dashboard

## Database Models

### Core Models

**seagrass (User Model)**
- User registration information
- Login/logout status
- Admin approval/rejection workflow

**hydra (Project Model)**
- Project metadata
- Module-specific encrypted/decrypted data
- Project status tracking
- Report storage

## Configuration

### Email Configuration
Located in `seagrass_project/settings.py`:
```python
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your_email@gmail.com'
EMAIL_HOST_PASSWORD = 'your_app_password'  # Use App Password for Gmail
```

### Logging Configuration
Logs are stored in:
- `logs/seagrass.log` - General application logs
- `logs/security.log` - Security-related events

### Media Files
- Upload directory: `media/Final_Report/`
- Ensure proper permissions on media directory

## API Endpoints

### Admin Module
- `/` - Homepage
- `/adminlogin/` - Admin login
- `/adminhome/` - Admin dashboard
- `/security/` - Security dashboard
- `/requirements/` - Requirements management
- `/final_report/<project_id>/` - Generate final report

### AquaForge Module
- `/aqua_home/` - Module home
- `/aqua_scan/` - Data scanning
- `/aqua_calculation/<project_id>/` - Process calculations

### StressEval Module
- `/stress_home/` - Module home
- `/stress_scan/` - Stress testing
- `/stress_calculation/<project_id>/` - Process results

### BioMonitor Module
- `/bio_home/` - Module home
- `/bio_scan/` - Biological scanning
- `/bio_calculation/<project_id>/` - Analyze results

### EcoReport Module
- `/eco_home/` - Module home
- `/eco_scan/` - Environmental scanning
- `/eco_calculation/<project_id>/` - Generate eco report

## Troubleshooting

### Common Issues

**Database Connection Error**
- Verify MySQL is running
- Check database credentials in settings.py
- Ensure database exists: `CREATE DATABASE seagrass;`

**Missing Dependencies**
```bash
pip install -r requirements.txt
```

**Static Files Not Loading**
```bash
python manage.py collectstatic --clear --noinput
```

**Permission Denied on Media Folder**
```bash
# Linux/Mac
chmod -R 755 media/
```

### Django Management Commands

```bash
# Check system health
python manage.py check

# Create database tables
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Run development server
python manage.py runserver

# Collect static files
python manage.py collectstatic

# Create migration files
python manage.py makemigrations

# View SQL migration
python manage.py sqlmigrate app_name migration_number

# Run tests
python manage.py test

# Access Django shell
python manage.py shell
```

## Project Structure

```
seagrass/
├── seagrass_project/    # Main project settings
│   ├── settings.py      # Django configuration
│   ├── urls.py          # URL routing
│   ├── wsgi.py          # WSGI configuration
│   ├── middleware.py    # Custom middleware
│   └── validators.py    # Custom validators
├── ad_min/              # Admin module
├── aquaforge/           # AquaForge module
├── stresseval/          # StressEval module
├── bio_monitor/         # BioMonitor module
├── eco_report/          # EcoReport module
├── static/              # Static files (CSS, JS, images)
├── templates/           # HTML templates
├── media/               # User uploads and reports
├── logs/                # Application logs
├── manage.py            # Django management script
├── requirements.txt     # Python dependencies
└── virtualenv/          # Python virtual environment
```

## Development Tips

### Best Practices
1. Always work within the virtual environment
2. Keep secrets in environment variables (not in code)
3. Regular database backups in production
4. Monitor log files for errors and security issues
5. Keep Django and dependencies updated
6. Use git for version control
7. Write tests for new features

### Useful Commands

**Test the Project**
```bash
python manage.py test --failfast
```

**Check for Issues**
```bash
python manage.py check --deploy
```

**Access Django Shell**
```bash
python manage.py shell
```

**Backup Database**
```bash
mysqldump -u root -p seagrass > backup.sql
```

**Restore Database**
```bash
mysql -u root -p seagrass < backup.sql
```

## Support & Documentation

- [Django Documentation](https://docs.djangoproject.com/)
- [MySQL Documentation](https://dev.mysql.com/doc/)
- Security Best Practices: [OWASP](https://owasp.org/)

## License

This project is part of the MCA Final Project.

## Maintenance

### Regular Tasks
- Monitor disk space and database size
- Review security logs weekly
- Test backup procedures monthly
- Update dependencies quarterly
- Review and optimize slow queries
- Analyze error logs for issues

---

**Last Updated**: May 19, 2026  
**Project Version**: 1.0  
**Django Version**: 5.2.12  
**Python Version**: 3.11.0
