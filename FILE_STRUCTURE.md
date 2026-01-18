# 📁 Face Detection Smart Door Server - File Structure

## Complete Project Files

```
face-door-server/
│
├── 📄 app.py                      # Main Flask application - START HERE
├── ⚙️ config.py                    # Configuration settings
├── 💾 storage.py                   # Storage & photo management
│
├── 📂 routes/                      # All server routes (modular)
│   ├── __init__.py                # Routes initialization
│   ├── api.py                     # API endpoints for ESP32-CAM
│   ├── web.py                     # Web page routes
│   └── dashboard.py               # Dashboard view functions
│
├── 📂 templates/                   # HTML templates
│   ├── __init__.py                # Package init
│   └── html_templates.py          # All HTML templates
│
├── 📋 requirements.txt             # Python dependencies
├── 🚀 Procfile                     # Deployment configuration
├── 🐍 runtime.txt                  # Python version
├── ☁️ render.yaml                  # Render.com config
├── 🚫 .gitignore                   # Git ignore file
│
├── 📖 README.md                    # Main documentation
└── 🚀 DEPLOYMENT.md                # Quick deployment guide
```

## 📝 What Each File Does

### Core Files

**app.py** - Main application file
- Initializes Flask app
- Registers all routes
- Starts the server
- **This is where the server starts!**

**config.py** - Configuration
- Server settings
- Folder paths
- Environment variables
- Easy to modify settings

**storage.py** - Data management
- Saves photos from ESP32-CAM
- Manages logs and alerts
- Handles file operations
- In-memory storage arrays

### Routes (Endpoints)

**routes/api.py** - ESP32-CAM Communication
- `/api/log` - Receive access logs
- `/api/alert` - Receive security alerts
- `/api/status` - Receive status updates
- `/api/logs` - Get logs as JSON
- `/api/health` - Health check

**routes/web.py** - Web Pages
- `/logs` - View logs page
- `/alerts` - View alerts page
- `/photos/<type>` - Photo galleries
- `/status` - Status page
- Photo viewing and download

**routes/dashboard.py** - View Functions
- Renders HTML templates
- Passes data to templates
- Dashboard logic

### Templates

**templates/html_templates.py** - All HTML
- Dashboard template
- Logs table
- Alerts page
- Photo gallery
- Status page
- API documentation
- Modern, responsive design

### Deployment Files

**requirements.txt** - Python packages needed
```
flask==3.0.0
gunicorn==21.2.0
```

**Procfile** - Tells server how to start
```
web: gunicorn app:app
```

**runtime.txt** - Python version
```
python-3.11.5
```

**render.yaml** - Render.com configuration
- Auto-deployment settings
- Environment setup

**.gitignore** - Files to ignore in git
- Python cache files
- Uploaded photos
- Log files
- Environment variables

## 🎯 Key Features by File

### app.py
✅ Server initialization
✅ Route registration
✅ Health check endpoint
✅ Port configuration

### storage.py
✅ Photo saving (base64 → file)
✅ Log file management
✅ Photo counting
✅ File retrieval

### routes/api.py
✅ Receive logs with photos
✅ Security alerts
✅ Status updates
✅ JSON responses

### routes/web.py
✅ Serve web pages
✅ Photo viewing
✅ File downloads

### templates/html_templates.py
✅ Beautiful dashboard
✅ Responsive design
✅ Photo galleries
✅ Real-time stats

## 🔧 How It All Works Together

1. **ESP32-CAM** sends photo + data
2. **app.py** receives the request
3. Routes to **api.py** `/api/log` endpoint
4. **storage.py** saves photo to disk
5. Log stored in memory
6. Response sent to ESP32
7. **Dashboard** shows new log
8. Photos appear in **gallery**

## 📦 Folders Created at Runtime

The server automatically creates these folders:

```
uploads/
├── authorized_photos/      # Photos of authorized people
└── unauthorized_photos/    # Photos of unauthorized attempts

logs/
├── access_log.json         # All access attempts
└── alerts.json             # All security alerts
```

## 🚀 How to Deploy

1. **Upload all files to GitHub**
2. **Go to Render.com**
3. **Connect repository**
4. **Deploy automatically**
5. **Get your URL**
6. **Use URL in ESP32-CAM code**

## 📊 Code Organization Benefits

✅ **Modular** - Easy to understand and modify
✅ **Scalable** - Add new features easily
✅ **Clean** - Each file has one purpose
✅ **Maintainable** - Find code quickly
✅ **Professional** - Industry best practices

## 🔍 File Dependencies

```
app.py
  ├── imports config.py
  ├── imports storage.py
  └── imports routes/
      ├── api.py
      │   └── imports storage.py
      ├── web.py
      │   └── imports storage.py
      └── dashboard.py
          └── imports templates/html_templates.py
```

## 💡 Customization Points

Want to modify something? Check these files:

- **Change server port?** → `config.py`
- **Add new API endpoint?** → `routes/api.py`
- **Modify dashboard?** → `templates/html_templates.py`
- **Change storage logic?** → `storage.py`
- **Add new page?** → `routes/web.py`

## 📝 Total Files Count

- **Python files:** 10
- **Config files:** 5
- **Documentation:** 2
- **Total:** 17 files

All organized, clean, and ready to deploy! 🎉
