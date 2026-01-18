"""
Web Routes for browser interface
Handles dashboard, logs, photos viewing
"""

from flask import Blueprint, send_file
from storage import get_photos, count_photos, get_photo_path
import os

web_bp = Blueprint('web', __name__)

@web_bp.route('/logs')
def logs_page():
    """Display access logs page"""
    from routes.dashboard import logs_view
    return logs_view()

@web_bp.route('/alerts')
def alerts_page():
    """Display alerts page"""
    from routes.dashboard import alerts_view
    return alerts_view()

@web_bp.route('/photos/<photo_type>')
def photos_page(photo_type):
    """Display photos page"""
    from routes.dashboard import photos_view
    return photos_view(photo_type)

@web_bp.route('/photo/<photo_type>/<filename>')
def get_photo(photo_type, filename):
    """Serve a specific photo"""
    if photo_type not in ['authorized', 'unauthorized']:
        return "Invalid photo type", 404
    
    filepath = get_photo_path(photo_type, filename)
    
    if os.path.exists(filepath):
        return send_file(filepath, mimetype='image/jpeg')
    return "Photo not found", 404

@web_bp.route('/download/<photo_type>/<filename>')
def download_photo(photo_type, filename):
    """Download a specific photo"""
    if photo_type not in ['authorized', 'unauthorized']:
        return "Invalid photo type", 404
    
    filepath = get_photo_path(photo_type, filename)
    
    if os.path.exists(filepath):
        return send_file(filepath, as_attachment=True, download_name=filename)
    return "Photo not found", 404

@web_bp.route('/status')
def status_page():
    """Display system status page"""
    from routes.dashboard import status_view
    return status_view()

@web_bp.route('/api/docs')
def api_docs():
    """Display API documentation"""
    from routes.dashboard import api_docs_view
    return api_docs_view()
