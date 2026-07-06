# Seagrass Project - Deployment Checklist

## Pre-Deployment Checklist

### Security Configuration
- [ ] Change `SECRET_KEY` in `settings.py` to a unique, strong value
- [ ] Set `DEBUG = False` in `settings.py`
- [ ] Add production domain(s) to `ALLOWED_HOSTS`
- [ ] Configure `SECURE_SSL_REDIRECT = True` for HTTPS
- [ ] Set `SESSION_COOKIE_SECURE = True`
- [ ] Set `CSRF_COOKIE_SECURE = True`
- [ ] Configure `SECURE_HSTS_SECONDS = 31536000`
- [ ] Set up SSL/TLS certificates (Let's Encrypt recommended)
- [ ] Configure firewall rules
- [ ] Set up IP whitelisting if needed

### Database Configuration
- [ ] Create production MySQL database
- [ ] Create dedicated database user with limited privileges
- [ ] Update database credentials in `settings.py`
- [ ] Run migrations: `python manage.py migrate`
- [ ] Test database connectivity
- [ ] Set up regular backup schedule
- [ ] Enable MySQL binary logging for backups
- [ ] Configure database replication if needed

### Static & Media Files
- [ ] Run `python manage.py collectstatic`
- [ ] Configure web server to serve static files efficiently
- [ ] Set proper permissions on media directory (755 or 750)
- [ ] Configure CDN for static assets (optional)
- [ ] Set up automated media file cleanup

### Email Configuration
- [ ] Update email credentials in `settings.py`
- [ ] Test email sending functionality
- [ ] Configure email templates
- [ ] Set up email logging
- [ ] Configure SPF/DKIM/DMARC records

### Logging & Monitoring
- [ ] Create logs directory with proper permissions
- [ ] Configure log rotation
- [ ] Set up error monitoring (e.g., Sentry)
- [ ] Configure application performance monitoring
- [ ] Set up uptime monitoring
- [ ] Configure security log analysis

### User Management
- [ ] Create superuser account(s)
- [ ] Set up user authentication
- [ ] Configure password policies
- [ ] Test login functionality
- [ ] Set up 2FA/MFA if needed

## Server Setup

### Operating System
- [ ] Ubuntu 20.04 LTS or equivalent (recommended)
- [ ] Apply all security patches and updates
- [ ] Disable unnecessary services
- [ ] Configure SELinux/AppArmor if applicable

### Web Server
- [ ] Install Nginx (recommended) or Apache
- [ ] Configure reverse proxy to Gunicorn/uWSGI
- [ ] Set up gzip compression
- [ ] Configure security headers
- [ ] Enable HTTP/2 support

### Application Server
- [ ] Install Gunicorn or uWSGI
- [ ] Create systemd service file
- [ ] Configure worker processes (2-4 * CPU cores)
- [ ] Set up process supervision with systemd
- [ ] Configure timeout settings

### Python Environment
- [ ] Install Python 3.11+
- [ ] Create virtual environment
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Verify all imports work correctly

## Testing Before Deployment

### Functionality Testing
- [ ] Test homepage loading
- [ ] Test user registration
- [ ] Test login/logout
- [ ] Test admin panel access
- [ ] Test all module URLs
- [ ] Test file upload/download
- [ ] Test report generation
- [ ] Test encryption/decryption
- [ ] Test email notifications

### Security Testing
- [ ] Test CSRF protection
- [ ] Test SQL injection prevention
- [ ] Test XSS protection
- [ ] Test authentication bypass attempts
- [ ] Test authorization checks
- [ ] Test rate limiting
- [ ] Run Django security check: `python manage.py check --deploy`

### Performance Testing
- [ ] Load test the application
- [ ] Check database query performance
- [ ] Monitor memory usage
- [ ] Monitor CPU usage
- [ ] Check response times

## Deployment Steps

### 1. Backup Current System (if applicable)
```bash
# Backup database
mysqldump -u username -p database_name > backup_$(date +%Y%m%d_%H%M%S).sql

# Backup application files
tar -czf app_backup_$(date +%Y%m%d_%H%M%S).tar.gz /path/to/app/
```

### 2. Deploy Application
```bash
# Clone/pull latest code
git pull origin main  # or copy files to server

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic --clear --noinput
```

### 3. Start Services
```bash
# Start application server
sudo systemctl start gunicorn

# Restart web server
sudo systemctl restart nginx

# Verify services are running
sudo systemctl status gunicorn
sudo systemctl status nginx
```

### 4. Health Checks
```bash
# Test application endpoint
curl http://localhost:8000/

# Check error logs
tail -f logs/seagrass.log
tail -f logs/security.log

# Monitor system resources
watch -n 1 'free -m && ps aux | grep gunicorn'
```

## Post-Deployment

### Verification
- [ ] Access application via domain
- [ ] Verify SSL certificate is valid
- [ ] Test all major functionality
- [ ] Check error logs for issues
- [ ] Monitor resource usage
- [ ] Verify backups are working
- [ ] Confirm email notifications work

### Monitoring Setup
- [ ] Set up error monitoring
- [ ] Configure log analysis
- [ ] Set up uptime monitoring
- [ ] Configure alerts
- [ ] Document alert procedures

### Documentation
- [ ] Update deployment documentation
- [ ] Document server configuration
- [ ] Create runbook for common tasks
- [ ] Document disaster recovery procedures
- [ ] Create incident response plan

## Rollback Plan

### If Deployment Fails
1. Restore application from backup
2. Restore database from backup
3. Restart services
4. Verify functionality
5. Investigate and document the issue

```bash
# Restore database
mysql -u username -p database_name < backup.sql

# Restore application
tar -xzf app_backup.tar.gz

# Restart services
sudo systemctl restart gunicorn nginx
```

## Regular Maintenance

### Daily Tasks
- [ ] Monitor error logs
- [ ] Check system resources
- [ ] Verify backups completed

### Weekly Tasks
- [ ] Review security logs
- [ ] Check database size
- [ ] Test backup restoration
- [ ] Review user access logs

### Monthly Tasks
- [ ] Review and update security patches
- [ ] Analyze performance metrics
- [ ] Review and optimize slow queries
- [ ] Test disaster recovery plan

### Quarterly Tasks
- [ ] Update dependencies
- [ ] Security audit
- [ ] Performance optimization
- [ ] Review access controls

## Emergency Contacts & Procedures

### Common Issues & Resolution

**Database Connection Error**
1. Check MySQL service status
2. Verify database credentials
3. Check network connectivity
4. Review database logs

**High Memory Usage**
1. Check for memory leaks
2. Increase available memory
3. Implement memory limits
4. Optimize code

**Slow Performance**
1. Analyze slow queries
2. Add database indexes
3. Implement caching
4. Optimize code

**SSL Certificate Issues**
1. Check certificate expiration
2. Renew certificate if needed
3. Verify certificate chain
4. Restart web server

## Support Resources

- Django Docs: https://docs.djangoproject.com/
- MySQL Docs: https://dev.mysql.com/doc/
- Nginx Docs: https://nginx.org/en/docs/
- Ubuntu Docs: https://help.ubuntu.com/
- Security Best Practices: https://owasp.org/

---

**Last Updated**: May 19, 2026
**Checklist Version**: 1.0
