from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
import os
import json

def security_dashboard(request):
    """Security monitoring dashboard for administrators"""
    
    # Check admin session
    if not request.session.get('admin_logged_in'):
        messages.error(request, "Please log in to access security dashboard")
        return redirect('/adminlogin/')

    # Read security logs
    security_logs = []
    log_file = os.path.join('logs', 'security.log')

    if os.path.exists(log_file):
        try:
            with open(log_file, 'r') as f:
                lines = f.readlines()[-100:]  # Last 100 entries
                for line in lines:
                    line = line.strip()
                    if not line: continue
                    
                    try:
                        log_entry = None
                        # Case 1: JSON log with prefix
                        if "Security Event: " in line:
                            json_str = line.split("Security Event: ")[1]
                            log_entry = json.loads(json_str)
                            # Ensure required fields
                            if not log_entry.get('message'):
                                log_entry['message'] = f"{log_entry.get('method', 'REQ')} {log_entry.get('path', '/')}"
                            if not log_entry.get('timestamp'):
                                # Extract timestamp from line prefix if possible
                                parts = line.split()
                                if len(parts) >= 3:
                                    log_entry['timestamp'] = f"{parts[1]} {parts[2]}"
                        
                        # Case 2: Pure JSON
                        elif line.startswith('{'):
                            log_entry = json.loads(line)
                        
                        # Case 3: Plain text log (from views.py)
                        else:
                            parts = line.split()
                            if len(parts) >= 3:
                                timestamp = f"{parts[1]} {parts[2]}"
                                message = " ".join(parts[5:]) if len(parts) > 5 else line
                                # Extract IP if present
                                ip = "N/A"
                                if "IP:" in message:
                                    ip = message.split("IP:")[1].strip().split()[0]
                                
                                log_entry = {
                                    'timestamp': timestamp,
                                    'ip': ip,
                                    'message': message,
                                    'user': 'Admin' if 'admin' in message.lower() else 'System'
                                }
                        
                        # Normalize log entry with default values
                        if log_entry:
                            log_entry.setdefault('timestamp', 'N/A')
                            log_entry.setdefault('ip', 'N/A')
                            log_entry.setdefault('message', 'Unknown event')
                            security_logs.append(log_entry)
                    except (json.JSONDecodeError, IndexError, Exception):
                        continue
        except Exception as e:
            security_logs = [{'error': f'Could not read log file: {str(e)}', 'timestamp': 'ERROR', 'ip': 'ERROR', 'message': str(e)}]

    # Security metrics
    recent_logs = security_logs
    failed_logins = len([log for log in recent_logs if 'Failed' in str(log.get('message', ''))])
    suspicious_activity = len([log for log in recent_logs if 'Suspicious' in str(log.get('message', '')) or 'Blocked' in str(log.get('message', ''))])

    context = {
        'security_logs': list(reversed(security_logs))[:20],  # Last 20 logs, newest first
        'failed_logins': failed_logins,
        'suspicious_activity': suspicious_activity,
        'total_logs': len(security_logs),
    }

    return render(request, 'ad_min/security_dashboard.html', context)

def security_status_api(request):
    """API endpoint for security status"""
    # Check admin session
    if not request.session.get('admin_logged_in'):
        return JsonResponse({'error': 'Unauthorized'}, status=403)

    # Mock security status data
    security_status = {
        'firewall': 'active',
        'encryption': 'enabled',
        'last_scan': timezone.now().isoformat(),
        'threats_detected': 0,
        'system_health': 'good'
    }

    return JsonResponse(security_status)