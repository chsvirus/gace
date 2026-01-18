# Face Detection Smart Door - Server

Cloud-based server for ESP32-CAM smart door system with face recognition.

## 🚀 Features

- ✅ Receive access logs from ESP32-CAM
- ✅ Store authorized/unauthorized photos
- ✅ Security alert notifications
- ✅ Web dashboard for monitoring
- ✅ RESTful API endpoints
- ✅ Real-time statistics
- ✅ Photo gallery with download

## 📁 Project Structure

```
face-door-server/
├── app.py                      # Main Flask application
├── config.py                   # Configuration settings
├── storage.py                  # Storage management
├── routes/
│   ├── __init__.py            # Routes initialization
│   ├── api.py                 # API endpoints
│   ├── web.py                 # Web routes
│   └── dashboard.py           # Dashboard views
├── templates/
│   └── html_templates.py      # HTML templates
├── requirements.txt            # Python dependencies
├── Procfile                    # Deployment config
├── render.yaml                 # Render.com config
├── runtime.txt                 # Python version
└── README.md                   # This file
```

## 🌐 Deploy to Render.com (FREE)

### Method 1: One-Click Deploy

1. Fork this repository
2. Go to [Render.com](https://render.com)
3. Sign up/Login
4. Click "New +" → "Web Service"
5. Connect your GitHub repository
6. Render will auto-detect and deploy
7. Get your URL: `https://your-app.onrender.com`

### Method 2: Manual Deploy

1. **Create Render account** at https://render.com

2. **Create New Web Service:**
   - Click "New +" → "Web Service"
   - Connect GitHub repository
   - Or use "Public Git Repository" and paste your repo URL

3. **Configure:**
   - Name: `face-detection-door`
   - Environment: `Python 3`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`

4. **Deploy:**
   - Click "Create Web Service"
   - Wait 2-3 minutes for deployment
   - Get URL: `https://face-detection-door.onrender.com`

## 📋 Alternative Deployment Options

### Railway.app

```bash
# Install Railway CLI
npm install -g @railway/cli

# Login
railway login

# Initialize
railway init

# Deploy
railway up
```

### Heroku

```bash
# Install Heroku CLI
# Then:
heroku create face-door-system
git push heroku main
```

### PythonAnywhere

1. Upload files to PythonAnywhere
2. Create new web app
3. Point to `app.py`
4. Reload web app

## 🔧 Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run server
python app.py

# Server will start at http://localhost:5000
```

## 📡 API Endpoints

### POST /api/log
Send access log from ESP32-CAM
```json
{
  "user": "John_Doe",
  "authorized": true,
  "timestamp": "1234567890",
  "device": "ESP32-CAM-001",
  "photo": "base64_encoded_image"
}
```

### POST /api/alert
Send security alert
```json
{
  "alert_type": "unauthorized_access",
  "message": "Unknown person detected",
  "timestamp": "1234567890",
  "device": "ESP32-CAM-001"
}
```

### GET /api/logs?limit=50
Get recent access logs as JSON

### GET /api/health
Health check endpoint

## 🖥️ Web Dashboard

- `/` - Main dashboard
- `/logs` - Access logs
- `/alerts` - Security alerts
- `/photos/authorized` - Authorized person photos
- `/photos/unauthorized` - Unauthorized attempt photos
- `/status` - System status
- `/api/docs` - API documentation

## ⚙️ Environment Variables

Create `.env` file (optional):

```bash
SECRET_KEY=your-secret-key
DEBUG=False
PORT=5000
```

## 📝 ESP32-CAM Configuration

After deployment, use your server URL in ESP32-CAM code:

```cpp
const char* serverUrl = "https://your-app.onrender.com/api/log";
const char* alertUrl = "https://your-app.onrender.com/api/alert";
```

## 🔒 Security Notes

- Change `SECRET_KEY` in production
- Use HTTPS (Render provides free SSL)
- Store sensitive data in environment variables
- Enable CORS if needed for web access

## 📸 Photo Storage

**Note:** Free hosting platforms have ephemeral storage (files may be deleted on restart).

For permanent storage, integrate:
- Cloudinary (Free tier)
- AWS S3 (Free tier)
- Google Drive API

## 🐛 Troubleshooting

### Server not starting
- Check logs in Render dashboard
- Verify all files are uploaded
- Check Python version compatibility

### Photos not saving
- Check folder permissions
- Verify base64 encoding
- Check file size limits

### Cannot connect from ESP32
- Verify HTTPS URL
- Check firewall settings
- Test with curl/Postman first

## 📞 Support

For issues or questions, check:
- Render.com documentation
- Flask documentation
- GitHub issues

## 📄 License

MIT License - Feel free to modify and use

---

Made with ❤️ for Smart Home Security
