from django.conf import settings
from django.http import HttpResponse
import re

class SecurityMiddleware:
    """
    Enhanced security middleware with comprehensive protection
    """

    def __init__(self, get_response):
        self.get_response = get_response

        # Security headers
        self.security_headers = {
            'X-Content-Type-Options': 'nosniff',
            'X-Frame-Options': 'DENY',
            'X-XSS-Protection': '1; mode=block',
            'Referrer-Policy': 'strict-origin-when-cross-origin',
            'Permissions-Policy': 'geolocation=(), microphone=(), camera=()',
            'Cross-Origin-Opener-Policy': 'same-origin',
        }

        # Content Security Policy
        self.csp = (
            "default-src 'self'; "
            "script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://cdnjs.cloudflare.com https://code.jquery.com https://ajax.googleapis.com; "
            "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://cdn.jsdelivr.net https://cdnjs.cloudflare.com https://use.fontawesome.com; "
            "font-src 'self' https://fonts.gstatic.com https://cdn.jsdelivr.net https://use.fontawesome.com; "
            "img-src 'self' data: https:; "
            "connect-src 'self' https://cdn.jsdelivr.net https://cdnjs.cloudflare.com https://ajax.googleapis.com https://code.jquery.com; "
            "frame-ancestors 'none';"
        )

    def __call__(self, request):
        # Check for suspicious patterns
        if self._is_suspicious_request(request):
            return HttpResponse('Suspicious activity detected', status=403)

        # Validate input data
        if request.method in ['POST', 'PUT', 'PATCH']:
            if not self._validate_input(request):
                return HttpResponse('Invalid input detected', status=400)

        response = self.get_response(request)

        # Add security headers
        for header, value in self.security_headers.items():
            response[header] = value

        # Add CSP header
        response['Content-Security-Policy'] = self.csp

        # Add HSTS in production
        if not settings.DEBUG:
            response['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'

        return response

    def _is_suspicious_request(self, request):
        """Check for common attack patterns"""
        suspicious_patterns = [
            r'<script[^>]*>.*?</script>',  # XSS attempts
            r'union.*select.*--',  # SQL injection
            r'../../../',  # Path traversal
            r'eval\(',  # Code injection
            r'document\.cookie',  # Cookie theft attempts
        ]

        # Check URL and query parameters
        check_data = [
            request.path,
            request.META.get('QUERY_STRING', ''),
            request.META.get('HTTP_USER_AGENT', ''),
            request.META.get('HTTP_REFERER', ''),
        ]

        for data in check_data:
            if data:
                for pattern in suspicious_patterns:
                    if re.search(pattern, data, re.IGNORECASE):
                        return True

        return False

    def _validate_input(self, request):
        """Validate input data for common issues"""
        try:
            # Check file uploads
            if request.FILES:
                for file in request.FILES.values():
                    # Check file size (max 10MB)
                    if file.size > 10 * 1024 * 1024:
                        return False

                    # Check file extension
                    allowed_extensions = ['.pdf', '.csv', '.xlsx', '.jpg', '.jpeg', '.png']
                    if not any(file.name.lower().endswith(ext) for ext in allowed_extensions):
                        return False

            # Check POST data
            for key, value in request.POST.items():
                if len(str(value)) > 10000:  # Max length check
                    return False

                # Check for null bytes
                if '\x00' in str(value):
                    return False

            return True

        except Exception:
            return False


class RateLimitMiddleware:
    """
    Simple rate limiting middleware
    """
    def __init__(self, get_response):
        self.get_response = get_response
        self.requests = {}

    def __call__(self, request):
        # Get client IP
        ip = self._get_client_ip(request)

        # Simple rate limiting (100 requests per minute)
        import time
        current_time = int(time.time() / 60)  # Per minute

        if ip not in self.requests:
            self.requests[ip] = {}

        if current_time not in self.requests[ip]:
            self.requests[ip][current_time] = 0

        self.requests[ip][current_time] += 1

        # Clean old entries
        old_times = [t for t in self.requests[ip].keys() if t < current_time - 5]
        for t in old_times:
            del self.requests[ip][t]

        # Check rate limit
        if self.requests[ip][current_time] > 100:
            return HttpResponse('Rate limit exceeded', status=429)

        return self.get_response(request)

    def _get_client_ip(self, request):
        """Get the client IP address"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip


class AuditLogMiddleware:
    """
    Audit logging middleware
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        import logging
        import json

        # Log security-relevant actions
        if request.path.startswith('/admin') or 'login' in request.path.lower():
            logger = logging.getLogger('security')

            log_data = {
                'timestamp': request.META.get('REQUEST_TIME', ''),
                'ip': self._get_client_ip(request),
                'user_agent': request.META.get('HTTP_USER_AGENT', ''),
                'method': request.method,
                'path': request.path,
                'user': str(request.user) if hasattr(request, 'user') else 'Anonymous',
            }

            logger.info(f"Security Event: {json.dumps(log_data)}")

        response = self.get_response(request)
        return response

    def _get_client_ip(self, request):
        """Get the client IP address"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip