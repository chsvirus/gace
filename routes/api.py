"""
API Routes for ESP32-CAM communication
Handles logs, alerts, and status updates
"""

from flask import Blueprint, request, jsonify
from datetime import datetime
from storage import access_logs, alerts, save_photo, save_log_to_file, save_alert_to_file

api_bp = Blueprint('api', __name__)

@api_bp.route('/log', methods=['POST'])
def receive_log():
    """
    Receive access log from ESP32-CAM
    Expected JSON:
    {
        "user": "string",
        "authorized": boolean,
        "timestamp": "string",
        "device": "string",
        "photo": "base64_string" (optional)
    }
    """
    try:
        data = request.get_json()
        
        # Add server timestamp
        data['server_timestamp'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Handle photo if included
        photo_filename = None
        if 'photo' in data and data['photo']:
            user_name = data.get('user', 'unknown')
            authorized = data.get('authorized', False)
            photo_filename = save_photo(data['photo'], authorized, user_name)
            data['photo'] = photo_filename
        
        # Store in memory
        access_logs.append(data)
        
        # Save to file
        save_log_to_file(data)
        
        # Log to console
        status = "✅ AUTHORIZED" if data.get('authorized') else "⛔ UNAUTHORIZED"
        print(f"[LOG] {status} - User: {data.get('user')}, Photo: {photo_filename or 'None'}")
        
        return jsonify({
            "status": "success",
            "message": "Log received",
            "photo_saved": photo_filename
        }), 200
        
    except Exception as e:
        print(f"[ERROR] Receiving log: {e}")
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 400

@api_bp.route('/alert', methods=['POST'])
def receive_alert():
    """
    Receive security alert from ESP32-CAM
    Expected JSON:
    {
        "alert_type": "string",
        "message": "string",
        "timestamp": "string",
        "device": "string"
    }
    """
    try:
        data = request.get_json()
        data['server_timestamp'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        # Store in memory
        alerts.append(data)
        
        # Save to file
        save_alert_to_file(data)
        
        # Log to console
        print(f"[ALERT] 🚨 {data.get('alert_type')}: {data.get('message')}")
        
        return jsonify({
            "status": "success",
            "message": "Alert received"
        }), 200
        
    except Exception as e:
        print(f"[ERROR] Receiving alert: {e}")
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 400

@api_bp.route('/status', methods=['POST'])
def receive_status():
    """
    Receive system status update from ESP32-CAM
    Expected JSON:
    {
        "status": "online",
        "door_state": "locked/unlocked",
        "wifi_strength": -45,
        "timestamp": "string"
    }
    """
    try:
        data = request.get_json()
        print(f"[STATUS] Door: {data.get('door_state')}, WiFi: {data.get('wifi_strength')} dBm")
        
        return jsonify({
            "status": "success"
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 400

@api_bp.route('/logs', methods=['GET'])
def get_logs():
    """Get access logs as JSON"""
    limit = request.args.get('limit', 50, type=int)
    return jsonify({
        "total": len(access_logs),
        "logs": access_logs[-limit:]
    })

@api_bp.route('/alerts', methods=['GET'])
def get_alerts():
    """Get alerts as JSON"""
    limit = request.args.get('limit', 50, type=int)
    return jsonify({
        "total": len(alerts),
        "alerts": alerts[-limit:]
    })

@api_bp.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    })
