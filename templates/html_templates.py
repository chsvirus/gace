"""
HTML Templates for web interface
All templates stored as strings for easy deployment
"""

# Common CSS styles
COMMON_STYLES = """
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    min-height: 100vh;
    padding: 20px;
}
.container {
    max-width: 1200px;
    margin: 0 auto;
    background: white;
    border-radius: 15px;
    box-shadow: 0 20px 60px rgba(0,0,0,0.3);
    overflow: hidden;
}
.header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 30px;
}
.header h1 { font-size: 2em; margin-bottom: 10px; }
.back-btn {
    display: inline-block;
    margin-top: 15px;
    padding: 10px 20px;
    background: rgba(255,255,255,0.2);
    color: white;
    text-decoration: none;
    border-radius: 5px;
    transition: background 0.3s;
}
.back-btn:hover { background: rgba(255,255,255,0.3); }
.content { padding: 30px; }
"""

DASHBOARD_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Face Detection Smart Door - Dashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        """ + COMMON_STYLES + """
        .stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            padding: 30px;
            background: #f8f9fa;
        }
        .stat-card {
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            text-align: center;
            transition: transform 0.3s;
        }
        .stat-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 5px 20px rgba(0,0,0,0.15);
        }
        .stat-number {
            font-size: 2.5em;
            font-weight: bold;
            color: #667eea;
        }
        .stat-label {
            color: #666;
            margin-top: 10px;
            font-size: 1.1em;
        }
        .nav-buttons {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            padding: 30px;
        }
        .nav-btn {
            display: block;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            text-decoration: none;
            border-radius: 10px;
            text-align: center;
            font-size: 1.2em;
            font-weight: bold;
            transition: transform 0.3s, box-shadow 0.3s;
        }
        .nav-btn:hover {
            transform: translateY(-3px);
            box-shadow: 0 5px 20px rgba(102, 126, 234, 0.4);
        }
        .icon { font-size: 2em; margin-bottom: 10px; }
        .footer {
            text-align: center;
            padding: 20px;
            background: #f8f9fa;
            color: #666;
        }
        .status-indicator {
            display: inline-block;
            width: 12px;
            height: 12px;
            border-radius: 50%;
            background: #2ecc71;
            animation: pulse 2s infinite;
            margin-right: 8px;
        }
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔐 Face Detection Smart Door</h1>
            <p><span class="status-indicator"></span>Server Online & Monitoring</p>
        </div>
        
        <div class="stats">
            <div class="stat-card">
                <div class="stat-number">{{ total_logs }}</div>
                <div class="stat-label">Total Access Attempts</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{{ total_alerts }}</div>
                <div class="stat-label">Security Alerts</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{{ authorized_photos }}</div>
                <div class="stat-label">Authorized Photos</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{{ unauthorized_photos }}</div>
                <div class="stat-label">Unauthorized Photos</div>
            </div>
        </div>
        
        <div class="nav-buttons">
            <a href="/logs" class="nav-btn">
                <div class="icon">📋</div>
                View Access Logs
            </a>
            <a href="/alerts" class="nav-btn">
                <div class="icon">🚨</div>
                View Security Alerts
            </a>
            <a href="/photos/authorized" class="nav-btn">
                <div class="icon">✅</div>
                Authorized Photos
            </a>
            <a href="/photos/unauthorized" class="nav-btn">
                <div class="icon">⛔</div>
                Unauthorized Photos
            </a>
            <a href="/status" class="nav-btn">
                <div class="icon">📊</div>
                System Status
            </a>
            <a href="/api/docs" class="nav-btn">
                <div class="icon">📖</div>
                API Documentation
            </a>
        </div>
        
        <div class="footer">
            <p>Server Time: {{ server_time }}</p>
            <p style="margin-top: 10px; font-size: 0.9em;">Face Detection Smart Door System v2.0</p>
        </div>
    </div>
</body>
</html>
"""

LOGS_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Access Logs</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        """ + COMMON_STYLES + """
        table {
            width: 100%;
            border-collapse: collapse;
            background: white;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            border-radius: 10px;
            overflow: hidden;
        }
        thead {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        th, td {
            padding: 15px;
            text-align: left;
            border-bottom: 1px solid #eee;
        }
        th { font-weight: 600; }
        tr:hover { background: #f8f9fa; }
        .badge {
            display: inline-block;
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 0.9em;
            font-weight: 600;
        }
        .badge-success {
            background: #d4edda;
            color: #155724;
        }
        .badge-danger {
            background: #f8d7da;
            color: #721c24;
        }
        .photo-thumb {
            width: 60px;
            height: 60px;
            object-fit: cover;
            border-radius: 5px;
            cursor: pointer;
            transition: transform 0.3s;
        }
        .photo-thumb:hover {
            transform: scale(1.5);
        }
        .empty-state {
            text-align: center;
            padding: 60px 20px;
            color: #999;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📋 Access Logs</h1>
            <p>Total Entries: {{ total_logs }}</p>
            <a href="/" class="back-btn">← Back to Dashboard</a>
        </div>
        
        <div class="content">
            {% if logs %}
            <table>
                <thead>
                    <tr>
                        <th>#</th>
                        <th>Time</th>
                        <th>User</th>
                        <th>Status</th>
                        <th>Device</th>
                        <th>Photo</th>
                    </tr>
                </thead>
                <tbody>
                    {% for log in logs %}
                    <tr>
                        <td>{{ loop.index }}</td>
                        <td>{{ log.server_timestamp }}</td>
                        <td><strong>{{ log.user }}</strong></td>
                        <td>
                            {% if log.authorized %}
                            <span class="badge badge-success">✓ Authorized</span>
                            {% else %}
                            <span class="badge badge-danger">✗ Unauthorized</span>
                            {% endif %}
                        </td>
                        <td>{{ log.device }}</td>
                        <td>
                            {% if log.photo %}
                            <a href="/photo/{{ 'authorized' if log.authorized else 'unauthorized' }}/{{ log.photo }}" target="_blank">
                                <img src="/photo/{{ 'authorized' if log.authorized else 'unauthorized' }}/{{ log.photo }}" class="photo-thumb" alt="Photo">
                            </a>
                            {% else %}
                            -
                            {% endif %}
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
            {% else %}
            <div class="empty-state">
                <div style="font-size: 4em; margin-bottom: 20px;">📭</div>
                <h2>No logs yet</h2>
                <p>Access logs will appear here when the system detects activity</p>
            </div>
            {% endif %}
        </div>
    </div>
</body>
</html>
"""

ALERTS_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Security Alerts</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        """ + COMMON_STYLES + """
        .alert-card {
            background: #fff3cd;
            border-left: 4px solid #ffc107;
            padding: 20px;
            margin-bottom: 15px;
            border-radius: 5px;
        }
        .alert-card.danger {
            background: #f8d7da;
            border-left-color: #dc3545;
        }
        .alert-time {
            color: #666;
            font-size: 0.9em;
            margin-bottom: 10px;
        }
        .alert-type {
            font-weight: bold;
            color: #333;
            margin-bottom: 5px;
        }
        .empty-state {
            text-align: center;
            padding: 60px 20px;
            color: #999;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header" style="background: linear-gradient(135deg, #e74c3c 0%, #c0392b 100%);">
            <h1>🚨 Security Alerts</h1>
            <p>Total Alerts: {{ total_alerts }}</p>
            <a href="/" class="back-btn">← Back to Dashboard</a>
        </div>
        <div class="content">
            {% if alerts %}
                {% for alert in alerts %}
                <div class="alert-card {% if 'unauthorized' in alert.alert_type.lower() %}danger{% endif %}">
                    <div class="alert-time">{{ alert.server_timestamp }}</div>
                    <div class="alert-type">{{ alert.alert_type }}</div>
                    <div>{{ alert.message }}</div>
                    <div style="margin-top: 10px; font-size: 0.9em; color: #666;">
                        Device: {{ alert.device }}
                    </div>
                </div>
                {% endfor %}
            {% else %}
            <div class="empty-state">
                <div style="font-size: 4em; margin-bottom: 20px;">🔔</div>
                <h2>No alerts yet</h2>
                <p>Security alerts will appear here</p>
            </div>
            {% endif %}
        </div>
    </div>
</body>
</html>
"""

PHOTOS_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>{{ title }}</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        """ + COMMON_STYLES + """
        .photo-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
            gap: 20px;
        }
        .photo-card {
            background: white;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            overflow: hidden;
            transition: transform 0.3s, box-shadow 0.3s;
        }
        .photo-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 5px 20px rgba(0,0,0,0.2);
        }
        .photo-card img {
            width: 100%;
            height: 250px;
            object-fit: cover;
        }
        .photo-info {
            padding: 15px;
        }
        .photo-info h3 {
            margin-bottom: 8px;
            color: #333;
            font-size: 0.9em;
            word-wrap: break-word;
        }
        .photo-info p {
            color: #666;
            font-size: 0.85em;
            margin: 5px 0;
        }
        .download-btn {
            display: block;
            margin-top: 10px;
            padding: 8px 15px;
            background: #667eea;
            color: white;
            text-decoration: none;
            border-radius: 5px;
            text-align: center;
            transition: background 0.3s;
        }
        .download-btn:hover {
            background: #5568d3;
        }
        .empty-state {
            text-align: center;
            padding: 60px 20px;
            color: #999;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{{ icon }} {{ title }}</h1>
            <p>Total Photos: {{ total_photos }}</p>
            <a href="/" class="back-btn">← Back to Dashboard</a>
        </div>
        
        <div class="content">
            {% if photos %}
            <div class="photo-grid">
                {% for photo in photos %}
                <div class="photo-card">
                    <img src="/photo/{{ photo.type }}/{{ photo.filename }}" alt="{{ photo.filename }}">
                    <div class="photo-info">
                        <h3>{{ photo.filename }}</h3>
                        <p><strong>Date:</strong> {{ photo.date }}</p>
                        <p><strong>Size:</strong> {{ photo.size }}</p>
                        <a href="/download/{{ photo.type }}/{{ photo.filename }}" class="download-btn">
                            ⬇ Download
                        </a>
                    </div>
                </div>
                {% endfor %}
            </div>
            {% else %}
            <div class="empty-state">
                <div style="font-size: 4em; margin-bottom: 20px;">📷</div>
                <h2>No photos yet</h2>
                <p>Photos will appear here when captured by the system</p>
            </div>
            {% endif %}
        </div>
    </div>
</body>
</html>
"""

STATUS_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>System Status</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        """ + COMMON_STYLES + """
        .status-item {
            padding: 20px;
            margin-bottom: 15px;
            background: #f8f9fa;
            border-radius: 10px;
            border-left: 4px solid #667eea;
        }
        .status-label {
            font-weight: bold;
            color: #333;
            margin-bottom: 5px;
        }
        .status-value {
            color: #666;
            font-size: 1.1em;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📊 System Status</h1>
            <a href="/" class="back-btn">← Back to Dashboard</a>
        </div>
        <div class="content">
            <div class="status-item">
                <div class="status-label">Server Status</div>
                <div class="status-value">🟢 Online</div>
            </div>
            <div class="status-item">
                <div class="status-label">Server Time</div>
                <div class="status-value">{{ server_time }}</div>
            </div>
            <div class="status-item">
                <div class="status-label">Total Access Logs</div>
                <div class="status-value">{{ total_logs }}</div>
            </div>
            <div class="status-item">
                <div class="status-label">Total Alerts</div>
                <div class="status-value">{{ total_alerts }}</div>
            </div>
            {% if last_log %}
            <div class="status-item">
                <div class="status-label">Last Access Attempt</div>
                <div class="status-value">
                    User: {{ last_log.user }}<br>
                    Status: {% if last_log.authorized %}✅ Authorized{% else %}⛔ Unauthorized{% endif %}<br>
                    Time: {{ last_log.server_timestamp }}
                </div>
            </div>
            {% endif %}
        </div>
    </div>
</body>
</html>
"""

API_DOCS_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>API Documentation</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        """ + COMMON_STYLES + """
        .endpoint {
            background: #f8f9fa;
            padding: 20px;
            margin-bottom: 20px;
            border-radius: 10px;
            border-left: 4px solid #667eea;
        }
        .method {
            display: inline-block;
            padding: 5px 12px;
            border-radius: 5px;
            font-weight: bold;
            margin-right: 10px;
        }
        .method-post { background: #28a745; color: white; }
        .method-get { background: #007bff; color: white; }
        code {
            background: #2d2d2d;
            color: #f8f8f2;
            padding: 15px;
            border-radius: 5px;
            display: block;
            margin: 10px 0;
            overflow-x: auto;
            font-family: 'Courier New', monospace;
            font-size: 0.9em;
        }
        h3 { margin: 20px 0 10px 0; color: #333; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📖 API Documentation</h1>
            <p>Face Detection Smart Door Server API Reference</p>
            <a href="/" class="back-btn">← Back to Dashboard</a>
        </div>
        
        <div class="content">
            <h2>Base URL</h2>
            <code>https://your-server.com</code>
            
            <h2 style="margin-top: 30px;">Endpoints</h2>
            
            <div class="endpoint">
                <h3><span class="method method-post">POST</span>/api/log</h3>
                <p><strong>Description:</strong> Send access log from ESP32-CAM</p>
                <p><strong>Request Body:</strong></p>
                <code>{
  "user": "string",
  "authorized": boolean,
  "timestamp": "string",
  "device": "string",
  "photo": "base64_string" (optional)
}</code>
                <p><strong>Response:</strong></p>
                <code>{ "status": "success", "message": "Log received", "photo_saved": "filename.jpg" }</code>
            </div>
            
            <div class="endpoint">
                <h3><span class="method method-post">POST</span>/api/alert</h3>
                <p><strong>Description:</strong> Send security alert</p>
                <p><strong>Request Body:</strong></p>
                <code>{
  "alert_type": "string",
  "message": "string",
  "timestamp": "string",
  "device": "string"
}</code>
            </div>
            
            <div class="endpoint">
                <h3><span class="method method-get">GET</span>/api/logs</h3>
                <p><strong>Description:</strong> Get logs as JSON</p>
                <p><strong>Query Parameters:</strong> limit (default: 50)</p>
                <code>GET /api/logs?limit=100</code>
            </div>
            
            <div class="endpoint">
                <h3><span class="method method-get">GET</span>/api/health</h3>
                <p><strong>Description:</strong> Health check endpoint</p>
                <code>{ "status": "healthy", "timestamp": "2025-01-18T12:00:00" }</code>
            </div>
        </div>
    </div>
</body>
</html>
"""
