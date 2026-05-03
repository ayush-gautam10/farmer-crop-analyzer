# 🚀 Deployment Guide - Farmer Crop Analyzer

This guide will help you deploy your application to the internet for free using **Render** (backend) and **Vercel** (frontend).

## Prerequisites

✅ GitHub Account (free at https://github.com)
✅ Render Account (free at https://render.com)
✅ Vercel Account (free at https://vercel.com)
✅ MongoDB Atlas Account (free at https://www.mongodb.com/cloud/atlas)

---

## Step 1: Set Up MongoDB Atlas (Free Database)

### 1.1 Create a MongoDB Atlas Account
- Go to https://www.mongodb.com/cloud/atlas
- Click "Start free"
- Sign up with your email
- Verify your email

### 1.2 Create a Free Cluster
1. Click "Create" to create a new project
2. Give it a name (e.g., "Farmer Crop Analyzer")
3. Click "Create Project"
4. Click "Create a Deployment"
5. Select **M0 Free** tier
6. Choose your preferred region (closest to your users)
7. Click "Create Deployment"

### 1.3 Set Up Database Access
1. Go to "Security" → "Database Access"
2. Click "Add New Database User"
3. Create a username and password (save these!)
4. Select "Built-in role" → "Atlas admin"
5. Click "Add User"

### 1.4 Get Your Connection String
1. Go to "Deployment" → "Databases"
2. Click "Connect" on your cluster
3. Select "Drivers"
4. Copy the connection string
5. Replace `<username>` and `<password>` with your credentials
6. Replace the database name if needed

**Example connection string:**
```
mongodb+srv://username:password@cluster0.mongodb.net/farmer_crop_analyzer?retryWrites=true&w=majority
```

---

## Step 2: Push Your Project to GitHub

### 2.1 Create a GitHub Repository
1. Go to https://github.com/new
2. Create a repository named `farmer-crop-analyzer`
3. Do NOT initialize with README (we already have one)
4. Click "Create repository"

### 2.2 Push Your Code to GitHub
Run these commands in your project directory:

```bash
cd d:\FarmerCropAnalyzerApp
git add .
git commit -m "Initial commit: Farmer Crop Analyzer application"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/farmer-crop-analyzer.git
git push -u origin main
```

**Note:** Replace `YOUR_USERNAME` with your actual GitHub username.

---

## Step 3: Deploy Backend on Render

### 3.1 Connect Your GitHub Repository
1. Go to https://render.com
2. Click "New +"
3. Select "Web Service"
4. Click "Connect your own repository"
5. Search for `farmer-crop-analyzer`
6. Click "Connect"

### 3.2 Configure the Deployment
Fill in the form:
- **Name:** `farmer-crop-analyzer-api`
- **Environment:** Python
- **Region:** Oregon (or closest to you)
- **Branch:** main
- **Build Command:** `cd backend && pip install -r requirements.txt`
- **Start Command:** `cd backend && uvicorn main:app --host 0.0.0.0 --port $PORT`
- **Plan:** Free

### 3.3 Add Environment Variables
Click "Advanced" and add:

| Key | Value |
|-----|-------|
| MONGODB_URL | Your MongoDB connection string |
| DEBUG | False |

Click "Create Web Service"

⏳ **Wait 5-10 minutes for deployment to complete**

### 3.4 Get Your Backend URL
Once deployed, you'll see a URL like: `https://farmer-crop-analyzer-api.onrender.com`
**Save this URL** - you'll need it for the frontend!

---

## Step 4: Deploy Frontend on Vercel

### 4.1 Connect Your GitHub Repository
1. Go to https://vercel.com
2. Click "Add New..." → "Project"
3. Click "Import Git Repository"
4. Search for `farmer-crop-analyzer`
5. Click "Import"

### 4.2 Configure Project Settings
- **Framework Preset:** Create React App
- **Root Directory:** `./frontend`

### 4.3 Add Environment Variables
Before deploying, add this environment variable:

| Key | Value |
|-----|--------|
| REACT_APP_API_URL | `https://farmer-crop-analyzer-api.onrender.com` |

(Use your actual backend URL from Step 3.4)

### 4.4 Deploy
Click "Deploy"

⏳ **Wait 2-3 minutes for deployment to complete**

### 4.5 Get Your Frontend URL
Once deployed, you'll see a URL like: `https://farmer-crop-analyzer.vercel.app`

---

## Step 5: Update Your Code (Important!)

You need to update the frontend to use your deployed backend URL.

### Update the Frontend API Configuration

Edit `frontend/src/App.js` and look for any API calls. Update them to use your backend URL:

```javascript
// Old (local development)
const API_URL = "http://localhost:8000";

// New (production)
const API_URL = process.env.REACT_APP_API_URL || "http://localhost:8000";
```

Then commit and push:
```bash
git add frontend/src/App.js
git commit -m "Update API URL for production"
git push
```

This will automatically trigger a redeploy on Vercel.

---

## 🎉 You're Live!

Your application is now accessible to anyone on the internet:

- **Frontend:** https://farmer-crop-analyzer.vercel.app
- **Backend API:** https://farmer-crop-analyzer-api.onrender.com
- **API Docs:** https://farmer-crop-analyzer-api.onrender.com/docs

---

## Important Notes

### Free Tier Limitations

1. **Render (Backend)**
   - Free tier goes to sleep after 15 minutes of inactivity
   - First request after sleep takes 30 seconds to start
   - Limited to 750 hours/month

2. **Vercel (Frontend)**
   - Very fast deployment
   - Good performance
   - No sleep/timeout issues

3. **MongoDB Atlas (Database)**
   - Free M0 cluster with 512MB storage
   - Sufficient for initial testing
   - Maximum 3 free clusters

### To Avoid Free Tier Limitations

- Upgrade to paid plans when you have real users
- Render: $7/month gets you always-on servers
- Vercel: Always free for frontend
- MongoDB: $6-9/month for better database tier

---

## Troubleshooting

### Backend not connecting to database?
- Check MongoDB connection string in Render environment variables
- Ensure IP whitelist allows all IPs (in MongoDB Atlas Security)

### Frontend getting 502 errors?
- The backend might be asleep (cold start)
- Wait 30 seconds and refresh
- Or upgrade to paid Render plan for always-on

### Changes not reflecting?
- Push to GitHub
- Render and Vercel will auto-redeploy
- Check deployment logs in their dashboards

---

## Next Steps

1. Monitor your deployments in Render and Vercel dashboards
2. Add a custom domain if desired
3. Set up automatic backups for MongoDB
4. Plan for upgrade as usage grows

**Congratulations! Your app is now live! 🌾**
