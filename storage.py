"""
Storage management for logs and photos
Handles file storage and retrieval
"""

import os
import json
import base64
from datetime import datetime
from config import Config

# In-memory storage
access_logs = []
alerts = []

def init_storage():
    """Initialize storage directories"""
    folders = [
        Config.LOGS_FOLDER,
        Config.PHOTOS_FOLDER,
        Config.UNAUTHORIZED_FOLDER
    ]
    
    for folder in folders:
        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"✓ Created directory: {folder}")

def save_photo(photo_base64, authorized=True, user_name="unknown"):
    """
    Save photo from base64 string
    Returns filename if successful, None if failed
    """
    try:
        # Decode base64 image
        photo_data = base64.b64decode(photo_base64)
        
        # Generate filename
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        user = user_name.replace(' ', '_').replace('/', '_')
        filename = f"{user}_{timestamp}.jpg"
        
        # Determine folder
        folder = Config.PHOTOS_FOLDER if authorized else Config.UNAUTHORIZED_FOLDER
        filepath = os.path.join(folder, filename)
        
        # Save file
        with open(filepath, 'wb') as f:
            f.write(photo_data)
        
        print(f"✓ Photo saved: {filename}")
        return filename
        
    except Exception as e:
        print(f"✗ Error saving photo: {e}")
        return None

def save_log_to_file(log_data):
    """Save access log to JSON file"""
    try:
        filepath = os.path.join(Config.LOGS_FOLDER, 'access_log.json')
        with open(filepath, 'a') as f:
            f.write(json.dumps(log_data) + '\n')
        return True
    except Exception as e:
        print(f"Error saving log: {e}")
        return False

def save_alert_to_file(alert_data):
    """Save alert to JSON file"""
    try:
        filepath = os.path.join(Config.LOGS_FOLDER, 'alerts.json')
        with open(filepath, 'a') as f:
            f.write(json.dumps(alert_data) + '\n')
        return True
    except Exception as e:
        print(f"Error saving alert: {e}")
        return False

def get_photos(photo_type='authorized'):
    """Get list of photos with metadata"""
    folder = Config.PHOTOS_FOLDER if photo_type == 'authorized' else Config.UNAUTHORIZED_FOLDER
    
    if not os.path.exists(folder):
        return []
    
    photos = []
    for filename in sorted(os.listdir(folder), reverse=True):
        if filename.endswith(('.jpg', '.png', '.jpeg')):
            filepath = os.path.join(folder, filename)
            file_stat = os.stat(filepath)
            photos.append({
                'filename': filename,
                'type': photo_type,
                'date': datetime.fromtimestamp(file_stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S'),
                'size': f"{file_stat.st_size / 1024:.1f} KB"
            })
    
    return photos

def count_photos(photo_type='authorized'):
    """Count number of photos"""
    folder = Config.PHOTOS_FOLDER if photo_type == 'authorized' else Config.UNAUTHORIZED_FOLDER
    
    if not os.path.exists(folder):
        return 0
    
    return len([f for f in os.listdir(folder) if f.endswith(('.jpg', '.png', '.jpeg'))])

def get_photo_path(photo_type, filename):
    """Get full path to photo"""
    folder = Config.PHOTOS_FOLDER if photo_type == 'authorized' else Config.UNAUTHORIZED_FOLDER
    return os.path.join(folder, filename)
