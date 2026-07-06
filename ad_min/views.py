from django.contrib import messages
from django.shortcuts import render,redirect
from ad_min.models import seagrass,hydra
from django.core.mail import send_mail
from ad_min.utils import generate_project_key, encode_key

# Create your views here.

# homepage.......

def home(request):
    return render(request,'homepage/homepage.html')

# # admin login & logout

import os
import json
import logging
from django.contrib import messages
from django.shortcuts import render, redirect
from ad_min.models import seagrass, hydra
from django.core.mail import send_mail
from django.core.exceptions import ValidationError
from django.contrib.auth.hashers import make_password, check_password
from django.utils import timezone
from datetime import timedelta
import re

# Security logger
security_logger = logging.getLogger('security')

# Login attempt tracking
login_attempts = {}

def adminlogin(request):
    client_ip = get_client_ip(request)

    # Check if IP is blocked due to too many failed attempts
    if is_ip_blocked(client_ip):
        security_logger.warning(f"Blocked login attempt from IP: {client_ip}")
        messages.error(request, "Too many failed login attempts. Please try again later.")
        return render(request, 'ad_min/admin_login.html')

    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')

        # Input validation
        if not email or not password:
            messages.error(request, "Email and password are required.")
            return render(request, 'ad_min/admin_login.html')

        if not is_valid_email(email):
            messages.error(request, "Invalid email format.")
            track_failed_attempt(client_ip)
            return render(request, 'ad_min/admin_login.html')

        # Get admin credentials from environment
        admin_email = os.environ.get('SEAGRASS_ADMIN_EMAIL', "admin@gmail.com")
        admin_pass = os.environ.get('SEAGRASS_ADMIN_PASSWORD', "admin")

        # Check credentials
        if email == admin_email and password == admin_pass:
            # Reset failed attempts on successful login
            reset_failed_attempts(client_ip)

            security_logger.info(f"Successful admin login from IP: {client_ip}")
            messages.success(request, "Admin Login Successful")
            request.session['admin_logged_in'] = True
            request.session['admin_email'] = email
            request.session.set_expiry(3600)  # 1 hour session
            return redirect("/adminhome/")
        else:
            track_failed_attempt(client_ip)
            security_logger.warning(f"Failed admin login attempt from IP: {client_ip}, Email: {email}")
            messages.error(request, "Invalid credentials")
            return render(request, 'ad_min/admin_login.html')

    else:
        return render(request, 'ad_min/admin_login.html')


def adminlogout(request):
    security_logger.info(f"Admin logout from IP: {get_client_ip(request)}")
    request.session.flush()
    messages.info(request, 'Admin Logout Successful')
    return redirect('/')

# Security helper functions
def get_client_ip(request):
    """Get the client IP address"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

def is_valid_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def track_failed_attempt(ip):
    """Track failed login attempts"""
    current_time = timezone.now()

    if ip not in login_attempts:
        login_attempts[ip] = []

    # Remove old attempts (older than 15 minutes)
    login_attempts[ip] = [
        attempt for attempt in login_attempts[ip]
        if current_time - attempt < timedelta(minutes=15)
    ]

    login_attempts[ip].append(current_time)

def is_ip_blocked(ip):
    """Check if IP should be blocked due to too many failed attempts"""
    if ip not in login_attempts:
        return False

    current_time = timezone.now()
    recent_attempts = [
        attempt for attempt in login_attempts[ip]
        if current_time - attempt < timedelta(minutes=15)
    ]

    return len(recent_attempts) >= 5  # Block after 5 failed attempts

def reset_failed_attempts(ip):
    """Reset failed attempts for successful login"""
    if ip in login_attempts:
        del login_attempts[ip]

# admin home...............

def adminhome(request):
    if not request.session.get('admin_logged_in'):
        return redirect('adminlogin')

    # Get dashboard metrics
    total_projects = hydra.objects.count()
    active_users = seagrass.objects.filter(approve=True).count()
    pending_approvals = seagrass.objects.filter(approve=False, reject=False).count()
    completed_scans = hydra.objects.filter(status="Completed").count()
    finalized_reports = hydra.objects.filter(report=True).count()

    # Get project status counts
    pending_count = hydra.objects.filter(status="Pending").count()
    aquaforge_count = hydra.objects.filter(aqua_scanned=True).count()
    stresseval_count = hydra.objects.filter(stress_scanned=True).count()
    biomonitor_count = hydra.objects.filter(bio_scanned=True).count()
    ecoreport_count = hydra.objects.filter(eco_scanned=True).count()
    completed_count = hydra.objects.filter(status="Completed").count()

    # Security Overview
    log_file = os.path.join('logs', 'security.log')
    security_logs = []
    failed_logins = 0
    if os.path.exists(log_file):
        try:
            with open(log_file, 'r') as f:
                lines = f.readlines()[-100:]
                for line in lines:
                    line = line.strip()
                    if not line: continue
                    try:
                        if "Security Event: " in line:
                            json_str = line.split("Security Event: ")[1]
                            log = json.loads(json_str)
                            if not log.get('message'):
                                log['message'] = f"{log.get('method', 'REQ')} {log.get('path', '/')}"
                            security_logs.append(log)
                        elif line.startswith('{'):
                            log = json.loads(line)
                            security_logs.append(log)
                        else:
                            parts = line.split()
                            if len(parts) >= 3:
                                message = " ".join(parts[5:]) if len(parts) > 5 else line
                                security_logs.append({
                                    'timestamp': f"{parts[1]} {parts[2]}",
                                    'message': message,
                                    'ip': message.split("IP:")[1].strip().split()[0] if "IP:" in message else "N/A"
                                })
                    except: continue
            
            failed_logins = len([log for log in security_logs if 'Failed' in str(log.get('message', ''))])
        except: pass

    # Get recent projects (last 10)
    recent_projects = hydra.objects.order_by('-id')[:10]
    
    # Get recent users
    recent_users = seagrass.objects.order_by('-id')[:5]

    context = {
        'total_projects': total_projects,
        'active_users': active_users,
        'pending_approvals': pending_approvals,
        'completed_scans': completed_scans,
        'pending_count': pending_count,
        'aquaforge_count': aquaforge_count,
        'stresseval_count': stresseval_count,
        'biomonitor_count': biomonitor_count,
        'ecoreport_count': ecoreport_count,
        'completed_count': completed_count,
        'recent_projects': recent_projects,
        'recent_users': recent_users,
        'failed_logins': failed_logins,
            'finalized_reports': finalized_reports,
        'security_logs': security_logs[-5:],
    }

    return render(request, 'ad_min/admin_home.html', context)

# admin requirements

def requirements(request):
    if request.method == 'POST':
        material_type = request.POST.get('material_type')
        box_size = request.POST.get('box_size')
        ocean_depth_range = request.POST.get('ocean_depth_range')
        seagrass_type = request.POST.get('seagrass_type')
        
        
        # Get the next sequential project number
        last_project = hydra.objects.order_by('-id').first()
        if last_project:
            # Extract the number from "Project:X" and increment
            try:
                last_num = int(last_project.project_id.split(':')[1])
                next_num = last_num + 1
            except (ValueError, IndexError):
                next_num = last_project.id + 1
        else:
            next_num = 1
        
        project_id = f"Project:{next_num}"

        # Generate unique keys for each module
        aqua_key = encode_key(generate_project_key())
        stress_key = encode_key(generate_project_key())
        bio_key = encode_key(generate_project_key())
        eco_key = encode_key(generate_project_key())

        # Create new project with all keys pre-generated
        new_project = hydra(
            material_type=material_type,
            box_size=box_size, 
            ocean_depth_range=ocean_depth_range,
            seagrass_type=seagrass_type,
            project_id=project_id,
            aqua_decryption_key=aqua_key,
            stress_decryption_key=stress_key,
            bio_decryption_key=bio_key,
            eco_decryption_key=eco_key
        )
        new_project.save()
        
        messages.info(request, f"{project_id} :: Requirements Uploaded successfully with unique encryption keys.")
        
        return redirect('/adminhome/')  # Redirect to chief home after successful submission
    
    return render(request, 'ad_min/requirements.html')





# #  approve & reject..........

import random
def approve(request,id):
    data=seagrass.objects.get(id=id)
    password=random.randint(1000,9999)
    print(password)
    data.password=password
    data.emp_id=f"SG:{password}"
    data.save()

    send_mail(
        '{0}:Username and Password'.format(data.department),
        'Hello {0},\n Your {1} profile has been Approved.\n Your Username is "{2}" and Password is "{3}".\n Make sure you use this Username and Password while your logging in to the portal of {1}.\n Thank You '.format(
            data.name,data.department, data.email,data.password),
        'anvi.aadiv@gmail.com',[data.email],  # the mail which is from user registration.
        fail_silently=False,
    )

    data.approve=True
    data.reject=False
    data.save()
    messages.info(request,f"{data.emp_id} : {data.department} Approval Successful,Kindly check the registered email for the login credentials.")
    return redirect("/adminhome/")



def reject(request,id):
    data = seagrass.objects.get(id=id)
    data.approve=False
    data.reject=True
    data.save()

    subject = 'Client Rejection'
    plain_message = f"Hi {data.name},\nYour registration was rejected due to some reasons.try this later!"
    send_mail(subject, plain_message,'anvi.aadiv@gmail.com',[data.email], fail_silently=False)

    # data.delete()
    messages.info(request, "Rejection Mail Sent to Client")
    return redirect("/adminhome/")


# approve & reject..........

def aquaapprove(request):
    data = seagrass.objects.filter(department='AQUAFORGE')
    return render(request, 'ad_min/aqua_approve.html',{'data': data})

def stressapprove(request):
    data = seagrass.objects.filter(department='STRESSEVAL')
    return render(request, 'ad_min/stress_approve.html',{'data': data})

def bioapprove(request):
    data = seagrass.objects.filter(department='BIO-MONITOR')
    return render(request, 'ad_min/bio_approve.html',{'data': data})

def ecoapprove(request):
    data = seagrass.objects.filter(department='ECO-REPORT')
    return render(request, 'ad_min/eco_approve.html',{'data': data})


# manage reports..........

def aquamanage(request):
    data = hydra.objects.all()
    return render(request, 'ad_min/aqua_manage.html',{'data': data})

def stressmanage(request):
    data = hydra.objects.all()
    return render(request, 'ad_min/stress_manage.html',{'data': data})

def biomanage(request):
    data = hydra.objects.all()
    return render(request, 'ad_min/bio_manage.html',{'data': data})

def ecomanage(request):
    data = hydra.objects.all()
    return render(request, 'ad_min/eco_manage.html',{'data': data})



# MANAGE STATUS

def managestatus(request):
    data = hydra.objects.all()
    return render(request, "ad_min/manage_status.html", {'data': data})

# PROJECT DETAIL VIEW

def project_detail(request, id):
    """Display project details and allow viewing/generating reports"""
    try:
        project = hydra.objects.get(id=id)
    except hydra.DoesNotExist:
        messages.error(request, "Project not found")
        return redirect('/adminhome/')
    
    context = {
        'project': project,
        'project_id': project.project_id,
    }
    return render(request, 'ad_min/project_detail.html', context)

def delete_project(request, id):
    if not request.session.get('admin_logged_in'):
        return redirect('adminlogin')
    try:
        project = hydra.objects.get(id=id)
        pid = project.project_id
        project.delete()
        messages.success(request, f"Project {pid} deleted successfully")
    except hydra.DoesNotExist:
        messages.error(request, "Project not found")
    return redirect('/managestatus/')

def delete_user(request, id):
    if not request.session.get('admin_logged_in'):
        return redirect('adminlogin')
    try:
        user = seagrass.objects.get(id=id)
        name = user.name
        user.delete()
        messages.success(request, f"User {name} deleted successfully")
    except seagrass.DoesNotExist:
        messages.error(request, "User not found")
    return redirect('/aquaapprove/')
# FINAL REPORT

from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import Table, TableStyle
from reportlab.graphics.shapes import Drawing
from reportlab.graphics.charts.barcharts import VerticalBarChart
from django.http import HttpResponse
from django.core.files.base import ContentFile
from django.shortcuts import redirect
from django.contrib import messages
from django.utils import timezone


def final_report(request, project_id):
    data = hydra.objects.get(project_id=project_id)

    import os
    from django.conf import settings
    
    # Create a BytesIO buffer to store PDF
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)

    # --- Dynamic Image Logic ---
    static_img_dir = os.path.join(settings.BASE_DIR, 'static', 'ad_min', 'img')
    
    # 1. Toolbox Selection (AQUAFORGE/STRESSEVAL)
    try:
        d_score = float(data.durability_score) if data.durability_score else 0
    except ValueError:
        d_score = 0
    
    if d_score > 80 and data.pressure_pass:
        toolbox_path = os.path.join(static_img_dir, 'toolbox_premium.png')
        toolbox_caption = "Manufacturing Visual: High-Performance Premium Unit"
    else:
        toolbox_path = os.path.join(static_img_dir, 'toolbox_standard.png')
        toolbox_caption = "Manufacturing Visual: Standard Deployment Unit"

    # 2. Seagrass Selection (BIO-MONITOR/ECO-REPORT)
    if (data.co2_absorbed and data.co2_absorbed > 500) or (data.protection_score and data.protection_score > 8):
        seagrass_path = os.path.join(static_img_dir, 'seagrass_lush.png')
        seagrass_caption = "Environmental Impact: Thriving High-Density Ecosystem"
    else:
        seagrass_path = os.path.join(static_img_dir, 'seagrass_sparse.png')
        seagrass_caption = "Environmental Impact: Sustained Ecological Development"

    def draw_header_and_border(c, page_num):
        # Draw a beautiful deep teal header banner
        c.setFillColor(colors.HexColor('#005c6e'))
        c.rect(0, 770, c._pagesize[0], 75, fill=1, stroke=0)
        
        # Draw a bright glowing neon green accent line below header banner
        c.setFillColor(colors.HexColor('#00ff66'))
        c.rect(0, 767, c._pagesize[0], 3, fill=1, stroke=0)
        
        # Border double lines in matching teal
        c.setStrokeColor(colors.HexColor('#005c6e'))
        c.setLineWidth(1)
        c.rect(25, 25, c._pagesize[0]-50, c._pagesize[1]-50, fill=0, stroke=1)
        c.rect(29, 29, c._pagesize[0]-58, c._pagesize[1]-58, fill=0, stroke=1)
        
        # Title text in white inside the header banner
        c.setFont("Helvetica-Bold", 14)
        c.setFillColor(colors.white)
        title_line1 = "MARINEROOT SCIENTIFIC TELEMETRY REPORT"
        text_width1 = c.stringWidth(title_line1, "Helvetica-Bold", 14)
        c.drawString((c._pagesize[0] - text_width1) / 2, 812, title_line1)
        
        c.setFont("Helvetica", 9)
        title_line2 = "ENVIRONMENTAL SEAGRASS DYNAMICS AND TOOL PRECISION ANALYTICS"
        text_width2 = c.stringWidth(title_line2, "Helvetica", 9)
        c.drawString((c._pagesize[0] - text_width2) / 2, 792, title_line2)
        
        # Footer
        c.setStrokeColor(colors.HexColor('#005c6e'))
        c.setLineWidth(1)
        c.line(40, 50, c._pagesize[0]-40, 50)
        
        c.setFont("Helvetica-Bold", 7)
        c.setFillColor(colors.HexColor('#005c6e'))
        c.drawString(45, 40, "CONFIDENTIAL - MARINEROOT SCIENTIFIC DATA PLATFORM")
        
        c.setFont("Helvetica", 7)
        c.drawRightString(c._pagesize[0]-45, 40, f"Page {page_num} of 2")

    def draw_project_badge(c, start_y):
        # Draw a beautiful badge for the Project ID
        c.setFillColor(colors.HexColor('#e6f3f5'))
        c.rect(50, start_y - 25, 495, 30, fill=1, stroke=0)
        
        c.setFont("Helvetica-Bold", 10)
        c.setFillColor(colors.HexColor('#005c6e'))
        c.drawString(65, start_y - 14, f"SYSTEM ANALYSIS ID: {data.project_id}")
        
        c.setFont("Helvetica", 8)
        c.setFillColor(colors.HexColor('#4a5568'))
        c.drawRightString(530, start_y - 14, f"DATE COMPILED: {timezone.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        return start_y - 45

    def draw_section(c, title, section_data, start_y):
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(colors.HexColor('#005c6e'))
        c.drawString(50, start_y, title)
        start_y -= 8  # small space between title and table
        
        # Table data formatting
        table_data = []
        # Header row
        table_data.append(["Evaluation Metric", "Recorded Telemetry Value"])
        for item in section_data:
            table_data.append([f"{item[0]}", f"{item[1]}"])
            
        table = Table(table_data, colWidths=[240, 255])
        
        # Color coding rows
        t_style = [
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#005c6e')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 6),
            ('TOPPADDING', (0, 0), (-1, 0), 6),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
            ('BOTTOMPADDING', (0, 1), (-1, -1), 5),
            ('TOPPADDING', (0, 1), (-1, -1), 5),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#b3d1d8')),
        ]
        
        # Add alternating row colors
        for idx in range(1, len(table_data)):
            if idx % 2 == 0:
                t_style.append(('BACKGROUND', (0, idx), (-1, idx), colors.HexColor('#f4f9fa')))
            else:
                t_style.append(('BACKGROUND', (0, idx), (-1, idx), colors.white))
                
        table.setStyle(TableStyle(t_style))
        table.wrapOn(c, 495, 400)
        w, table_height = table.wrap(495, 400)
        table.drawOn(c, 50, start_y - table_height)
        
        return start_y - table_height - 35

    # --- PAGE 1 ---
    draw_header_and_border(c, 1)
    y_position = 745
    y_position = draw_project_badge(c, y_position)

    sections = [
        ("AQUAFORGE", [
            ["Surface Area of Box (cm²)", f"{data.surface_area_of_box}"],
            ["Volume of Material (cm³)", f"{data.volume_of_material}"],
            ["Weight of Material (g)", f"{data.weight_of_material}"],
            ["Weight in Kilograms (kg)", f"{data.weight_in_kilograms}"],
        ]),
        ("STRESSEVAL", [
            ["Pressure Bar", f"{data.pressure_bar}"],
            ["Pressure Pass", "✔" if data.pressure_pass else "✘"],
            ["Leakage Pass", "✔" if data.leakage_pass else "✘"],
            ["Leakage Detected", "✔" if data.leakage_detected else "✘"],
            ["Durability Score (%)", f"{data.durability_score}"],
        ])
    ]

    for section_title, section_data in sections:
        y_position = draw_section(c, section_title, section_data, y_position)

    # --- Draw Bar Chart (Performance) ---
    c.setFont("Helvetica-Bold", 10)
    c.setFillColor(colors.HexColor('#005c6e'))
    c.drawString(50, y_position, "PERFORMANCE METRIC DISTRIBUTION")
    
    # Custom colored legends
    c.setFillColor(colors.HexColor('#00b4d8'))
    c.rect(340, y_position - 3, 10, 10, fill=1, stroke=0)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(355, y_position - 1, "Durability (%)")
    
    c.setFillColor(colors.HexColor('#2a9d8f'))
    c.rect(430, y_position - 3, 10, 10, fill=1, stroke=0)
    c.drawString(445, y_position - 1, "Protection Index (x10)")

    drawing = Drawing(495, 140)
    bc = VerticalBarChart()
    bc.x = 40
    bc.y = 15
    bc.height = 100
    bc.width = 415
    
    # Ensure values are floats for charting
    def safe_float(val):
        try:
            return float(val) if val else 0.0
        except ValueError:
            return 0.0

    bc.data = [
        [safe_float(data.durability_score)],
        [safe_float(data.protection_score) * 10]
    ]
    bc.strokeColor = colors.HexColor('#005c6e')
    bc.strokeWidth = 0.5
    bc.bars[0].fillColor = colors.HexColor('#00b4d8')  # Bright Cyan
    bc.bars[1].fillColor = colors.HexColor('#2a9d8f')  # Emerald Green
    
    bc.valueAxis.valueMin = 0
    bc.valueAxis.valueMax = 100
    bc.valueAxis.valueStep = 20
    bc.valueAxis.labels.fontName = 'Helvetica-Bold'
    bc.valueAxis.labels.fontSize = 8
    bc.valueAxis.labels.fillColor = colors.HexColor('#005c6e')
    
    bc.categoryAxis.labels.boxAnchor = 'ne'
    bc.categoryAxis.labels.dx = 8
    bc.categoryAxis.labels.dy = -2
    bc.categoryAxis.labels.fontName = 'Helvetica-Bold'
    bc.categoryAxis.labels.fontSize = 8
    bc.categoryAxis.labels.fillColor = colors.HexColor('#005c6e')
    bc.categoryAxis.categoryNames = ['Metrics Analysis']

    y_position -= 135
    drawing.add(bc)
    drawing.drawOn(c, 50, y_position)
    y_position -= 10

    # --- Draw Toolbox Image ---
    if os.path.exists(toolbox_path):
        img_w = 90
        img_h = 90
        x_img = (c._pagesize[0] - img_w) / 2
        y_img = y_position - img_h
        c.drawImage(toolbox_path, x_img, y_img, width=img_w, height=img_h, mask='auto', preserveAspectRatio=True)
        c.setFont("Helvetica-Oblique", 8)
        c.setFillColor(colors.HexColor('#4a5568'))
        caption_w = c.stringWidth(toolbox_caption, "Helvetica-Oblique", 8)
        c.drawString((c._pagesize[0] - caption_w) / 2, y_img - 10, toolbox_caption)

    # --- PAGE 2 ---
    c.showPage()
    draw_header_and_border(c, 2)
    y_position = 745
    y_position = draw_project_badge(c, y_position)

    bio_eco_sections = [
        ("BIO-MONITOR", [
            ["Available Seed Space (cm²)", f"{data.available_seed_space}"],
            ["Seed Growth Time (days)", f"{data.seed_growth_time}"],
        ]),
        ("ECO-REPORT", [
            ["Area Used (m²)", f"{data.area_used}"],
            ["CO₂ Absorbed per Year (kg)", f"{data.co2_absorbed}"],
            ["Marine Animals Supported", f"{data.animals_supported}"],
            ["Coastal Protection Score (/10)", f"{data.protection_score}"],
        ])
    ]

    for section_title, section_data in bio_eco_sections:
        y_position = draw_section(c, section_title, section_data, y_position)

    # --- Draw Seagrass Image ---
    if os.path.exists(seagrass_path):
        img_w = 260
        img_h = 130
        x_img = (c._pagesize[0] - img_w) / 2
        y_img = y_position - img_h
        c.drawImage(seagrass_path, x_img, y_img, width=img_w, height=img_h, mask='auto', preserveAspectRatio=True)
        c.setFont("Helvetica-Oblique", 8)
        c.setFillColor(colors.HexColor('#4a5568'))
        caption_w = c.stringWidth(seagrass_caption, "Helvetica-Oblique", 8)
        c.drawString((c._pagesize[0] - caption_w) / 2, y_img - 10, seagrass_caption)

    c.save()

    pdf_data = buffer.getvalue()
    buffer.close()

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="MARINEROOT_REPORT_{data.project_id}.pdf"'
    response.write(pdf_data)

    data.f_report.save(f"MARINEROOT_REPORT_{data.project_id}.pdf", ContentFile(pdf_data))
    data.rep = False
    data.report = True
    data.save()

    messages.success(request, f"{data.project_id}, Report Generated successfully")
    return redirect('/managestatus/')
