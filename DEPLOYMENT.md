# 🚀 Quick Deployment Guide

## Fastest Way: Deploy to Render.com in 5 Minutes

### Step 1: Prepare Your Code

1. **Upload all files to GitHub:**
   - Create new repository on GitHub
   - Upload all files from `face-door-server/` folder
   - Make repository public

### Step 2: Deploy to Render

1. **Go to https://render.com**
2. **Click "Get Started for Free"**
3. **Sign up** (use GitHub account for easy connection)
4. **Click "New +" → "Web Service"**
5. **Connect your GitHub repository**
6. **Render will auto-detect:**
   - Environment: Python
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`

7. **Click "Create Web Service"**

8. **Wait 2-3 minutes** for deployment

9. **Get your URL:** `https://your-app-name.onrender.com`

### Step 3: Test Your Server

Open your browser and go to:
```
https://your-app-name.onrender.com
```

You should see the dashboard!

### Step 4: Use URL in ESP32-CAM

In your ESP32-CAM code, use:
```cpp
const char* serverUrl = "https://your-app-name.onrender.com/api/log";
const char* alertUrl = "https://your-app-name.onrender.com/api/alert";
```

---

## Alternative: Railway.app (3 Minutes)

### Step 1: Upload to GitHub
Same as above

### Step 2: Deploy
1. Go to https://railway.app
2. Click "Start a New Project"
3. Choose "Deploy from GitHub repo"
4. Select your repository
5. Railway auto-deploys
6. Get URL: `https://your-app.railway.app`

---

## Alternative: Glitch.com (Instant!)

### Option 1: Import from GitHub
1. Go to https://glitch.com
2. Click "New Project"
3. Click "Import from GitHub"
4. Paste your repository URL
5. Instant deployment!
6. URL: `https://your-project.glitch.me`

### Option 2: Manual Upload
1. Go to https://glitch.com
2. Click "New Project" → "glitch-hello-python"
3. Delete default files
4. Upload all your files
5. Glitch auto-deploys
6. Get URL instantly

---

## Testing Your Deployment

### Test with curl:

```bash
# Test health endpoint
curl https://your-app.onrender.com/api/health

# Should return:
# {"status":"healthy","timestamp":"2025-01-18T..."}
```

### Test log endpoint:

```bash
curl -X POST https://your-app.onrender.com/api/log \
  -H "Content-Type: application/json" \
  -d '{
    "user": "Test_User",
    "authorized": true,
    "timestamp": "12345",
    "device": "ESP32-TEST"
  }'
```

### Test dashboard:
Open browser: `https://your-app.onrender.com`

---

## Troubleshooting

### "Application Error" or "Service Unavailable"
- Wait a few minutes (cold start)
- Check Render logs
- Verify all files uploaded correctly

### Cannot access dashboard
- Check if server is running in Render dashboard
- Try accessing `/health` endpoint
- Check browser console for errors

### ESP32 cannot connect
- Verify URL is correct (include https://)
- Check WiFi connection on ESP32
- Test server with curl first

---

## What's Next?

1. ✅ Deploy server (you're here!)
2. ⏭️ Get your server URL
3. ⏭️ Configure ESP32-CAM code
4. ⏭️ Test the system
5. ⏭️ Enroll your face
6. ⏭️ Use your smart door!

---

## Free Tier Limits

### Render.com
- ✅ Free forever
- ✅ Automatic HTTPS
- ⚠️ Spins down after 15 mins inactivity
- ⚠️ 750 hours/month free

### Railway.app
- ✅ $5 credit per month
- ✅ No sleep
- ✅ Faster than Render

### Glitch.com
- ✅ Free forever
- ⚠️ Sleeps after 5 mins inactivity
- ✅ Instant deployment

**Recommendation:** Use Railway.app for best performance, or Render.com for free forever option.

---

## Need Help?

1. Check server logs in Render dashboard
2. Test endpoints with Postman
3. Verify files are uploaded correctly
4. Check Python version compatibility

Ready to deploy? Let's go! 🚀
