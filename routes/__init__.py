"""
Routes package initialization
Registers all route blueprints
"""

from routes.api import api_bp
from routes.web import web_bp

def register_routes(app):
    """Register all route blueprints with the app"""
    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(web_bp)
    
    print("✓ Routes registered successfully")
