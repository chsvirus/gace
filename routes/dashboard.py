"""
Dashboard view functions
Renders HTML templates for web interface
"""

from flask import render_template_string
from datetime import datetime
from storage import access_logs, alerts, get_photos, count_photos
from templates.html_templates import (
    DASHBOARD_TEMPLATE,
    LOGS_TEMPLATE,
    ALERTS_TEMPLATE,
    PHOTOS_TEMPLATE,
    STATUS_TEMPLATE,
    API_DOCS_TEMPLATE
)

def dashboard_view():
    """Main dashboard view"""
    return render_template_string(
        DASHBOARD_TEMPLATE,
        total_logs=len(access_logs),
        total_alerts=len(alerts),
        authorized_photos=count_photos('authorized'),
        unauthorized_photos=count_photos('unauthorized'),
        server_time=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    )

def logs_view():
    """Access logs view"""
    logs_reversed = list(reversed(access_logs[-100:]))
    return render_template_string(
        LOGS_TEMPLATE,
        logs=logs_reversed,
        total_logs=len(access_logs)
    )

def alerts_view():
    """Security alerts view"""
    alerts_reversed = list(reversed(alerts[-100:]))
    return render_template_string(
        ALERTS_TEMPLATE,
        alerts=alerts_reversed,
        total_alerts=len(alerts)
    )

def photos_view(photo_type):
    """Photos gallery view"""
    if photo_type == 'authorized':
        title = "Authorized Person Photos"
        icon = "✅"
    elif photo_type == 'unauthorized':
        title = "Unauthorized Access Photos"
        icon = "⛔"
    else:
        return "Invalid photo type", 404
    
    photos = get_photos(photo_type)
    
    return render_template_string(
        PHOTOS_TEMPLATE,
        title=title,
        icon=icon,
        photos=photos,
        total_photos=len(photos)
    )

def status_view():
    """System status view"""
    last_log = access_logs[-1] if access_logs else None
    
    return render_template_string(
        STATUS_TEMPLATE,
        total_logs=len(access_logs),
        total_alerts=len(alerts),
        last_log=last_log,
        server_time=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    )

def api_docs_view():
    """API documentation view"""
    return render_template_string(API_DOCS_TEMPLATE)
