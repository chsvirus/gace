"""
Face Detection Smart Door - Main Application
Flask server for receiving logs, alerts, and photos from ESP32-CAM
"""

from flask import Flask, request, jsonify
from datetime import datetime
import os

# Import our modules
from routes import register_routes
from storage import init_storage, access_logs, alerts
from config import Config

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize storage directories
init_storage()

# Register all routes
register_routes(app)

@app.route('/')
def home():
    """Main dashboard"""
    from routes.dashboard import dashboard_view
    return dashboard_view()

@app.route('/health')
def health_check():
    """Health check endpoint for monitoring"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "total_logs": len(access_logs),
        "total_alerts": len(alerts)
    }), 200

if __name__ == '__main__':
    print("="*60)
    print("Face Detection Smart Door - Server Starting")
    print("="*60)
    print("\n🚀 Server Features:")
    print("  ✓ Access log storage with photos")
    print("  ✓ Security alert monitoring")
    print("  ✓ Authorized/Unauthorized photo galleries")
    print("  ✓ Web dashboard with statistics")
    print("  ✓ RESTful API endpoints")
    
    print("\n🌐 Server starting...")
    print("\n📖 Endpoints:")
    print("  • Dashboard:          /")
    print("  • Access Logs:        /logs")
    print("  • Security Alerts:    /alerts")
    print("  • Authorized Photos:  /photos/authorized")
    print("  • Unauthorized Photos: /photos/unauthorized")
    print("  • API Documentation:  /api/docs")
    print("  • Health Check:       /health")
    print("\n" + "="*60 + "\n")
    
    # Get port from environment variable (for cloud deployment)
    port = int(os.environ.get('PORT', 5000))
    
    # Run server
    app.run(host='0.0.0.0', port=port, debug=False)
