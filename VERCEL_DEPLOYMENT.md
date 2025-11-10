# 🚀 Deploy NexusShop to Vercel

This guide will help you deploy your complete e-commerce platform to Vercel.

## 📋 Prerequisites Checklist

Before deploying, you need:
- [ ] Node.js installed (required for Vercel CLI)
- [ ] GitHub account (already done ✅)
- [ ] Vercel account (free)
- [ ] MongoDB Atlas account (free)

---

## Step 1: Install Node.js (Required)

### Download & Install
1. Go to: https://nodejs.org/
2. Download **LTS version** (recommended)
3. Run installer (accept all defaults)
4. Restart PowerShell

### Verify Installation
```powershell
node --version
npm --version
```

---

## Step 2: Setup MongoDB Atlas (Required for Backend)

### Create Database
1. Visit: https://www.mongodb.com/cloud/atlas
2. Sign up for free account
3. Click "Build a Database"
4. Choose **FREE** M0 cluster
5. Select a region (closest to you)
6. Click "Create"

### Create Database User
1. Go to "Database Access"
2. Click "Add New Database User"
3. Create username & strong password
4. **Save credentials!** You'll need them

### Configure Network Access
1. Go to "Network Access"
2. Click "Add IP Address"
3. Click "Allow Access from Anywhere" (0.0.0.0/0)
4. Confirm

### Get Connection String
1. Go to "Database" → "Connect"
2. Choose "Connect your application"
3. Copy the connection string
4. It looks like: `mongodb+srv://username:<password>@cluster.mongodb.net/`
5. Replace `<password>` with your actual password

---

## Step 3: Deploy Frontend to Vercel (Via Dashboard)

### Option A: Deploy via Vercel Dashboard (Easiest)

1. **Go to Vercel**
   - Visit: https://vercel.com/
   - Click "Sign Up" or "Login"
   - Choose "Continue with GitHub"

2. **Import Repository**
   - Click "Add New..." → "Project"
   - Select "Import Git Repository"
   - Find: `Meghanaprakash24/NexUsShop`
   - Click "Import"

3. **Configure Frontend**
   - **Project Name**: `nexusshop-frontend` (or your choice)
   - **Framework Preset**: Vite
   - **Root Directory**: `nexusshop-frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`
   - **Install Command**: `npm install`

4. **Add Environment Variables**
   Click "Environment Variables" and add:
   ```
   Name: VITE_API_URL
   Value: [Leave empty for now, we'll update after backend is deployed]
   ```

5. **Deploy**
   - Click "Deploy"
   - Wait 2-3 minutes
   - You'll get a URL like: `nexusshop-frontend.vercel.app`

---

## Step 4: Deploy Backend to Vercel

### Create vercel.json for Backend

Create this file in your backend directory:

**Location**: `C:\Users\Lenovo\NexusShop-Complete\nexusshop-backend\vercel.json`

```json
{
  "version": 2,
  "builds": [
    {
      "src": "run.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "run.py"
    }
  ]
}
```

### Update Backend for Vercel

Create **api/index.py** (Vercel entry point):

**Location**: `C:\Users\Lenovo\NexusShop-Complete\nexusshop-backend\api\index.py`

```python
from app import create_app

app = create_app()
```

### Deploy Backend via Dashboard

1. **Go to Vercel Dashboard**
   - Click "Add New..." → "Project"
   - Import same repository again

2. **Configure Backend**
   - **Project Name**: `nexusshop-backend`
   - **Framework Preset**: Other
   - **Root Directory**: `nexusshop-backend`
   - **Build Command**: (leave empty)
   - **Output Directory**: (leave empty)

3. **Add Environment Variables**
   ```
   MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/nexusshop
   SECRET_KEY=your-secret-key-here
   JWT_SECRET_KEY=your-jwt-secret-here
   FLASK_ENV=production
   DEBUG=False
   CORS_ORIGINS=https://nexusshop-frontend.vercel.app
   ```

   **Generate strong keys**:
   ```powershell
   # In PowerShell, generate random keys:
   -join ((65..90) + (97..122) + (48..57) | Get-Random -Count 32 | % {[char]$_})
   ```

4. **Deploy**
   - Click "Deploy"
   - You'll get: `nexusshop-backend.vercel.app`

---

## Step 5: Connect Frontend to Backend

### Update Frontend Environment Variable

1. Go to your **frontend project** in Vercel
2. Go to "Settings" → "Environment Variables"
3. Edit `VITE_API_URL`:
   ```
   Value: https://nexusshop-backend.vercel.app
   ```
4. Click "Save"
5. Go to "Deployments" → "Redeploy"

---

## Step 6: Update CORS in Backend

1. Go to your **backend project** in Vercel
2. Go to "Settings" → "Environment Variables"
3. Edit `CORS_ORIGINS` to include your frontend URL:
   ```
   Value: https://nexusshop-frontend.vercel.app,https://nexusshop-frontend-*.vercel.app
   ```
4. Redeploy backend

---

## 🎯 Alternative: Deploy via Vercel CLI

### Install Vercel CLI
```powershell
npm install -g vercel
```

### Login to Vercel
```powershell
vercel login
```

### Deploy Frontend
```powershell
cd C:\Users\Lenovo\NexusShop-Complete\nexusshop-frontend
vercel
```
Follow prompts:
- Link to existing project: No
- Project name: nexusshop-frontend
- Directory: ./
- Build settings: Yes (auto-detected)

### Deploy Backend
```powershell
cd C:\Users\Lenovo\NexusShop-Complete\nexusshop-backend
vercel
```

### Add Environment Variables (CLI)
```powershell
vercel env add MONGODB_URI production
# Paste your MongoDB connection string

vercel env add SECRET_KEY production
# Paste your secret key

vercel env add CORS_ORIGINS production
# Paste your frontend URL
```

---

## 📊 Deployment Checklist

### Pre-Deployment
- [x] Code pushed to GitHub
- [ ] Node.js installed
- [ ] MongoDB Atlas cluster created
- [ ] Database user created
- [ ] Network access configured

### Frontend Deployment
- [ ] Vercel account created
- [ ] Frontend imported to Vercel
- [ ] Build settings configured
- [ ] Frontend deployed successfully
- [ ] Frontend URL obtained

### Backend Deployment
- [ ] vercel.json created
- [ ] Backend imported to Vercel
- [ ] Environment variables set
- [ ] Backend deployed successfully
- [ ] Backend URL obtained

### Post-Deployment
- [ ] Frontend URL updated in backend CORS
- [ ] Backend URL updated in frontend env
- [ ] Both apps redeployed
- [ ] Test the live application
- [ ] MongoDB connection verified

---

## 🧪 Testing Your Deployment

### Test Backend
Visit: `https://your-backend.vercel.app/health`

Should see:
```json
{
  "status": "healthy",
  "service": "NexusShop API"
}
```

### Test API
Visit: `https://your-backend.vercel.app/api/v1/products`

Should see:
```json
{
  "success": true,
  "data": [],
  "pagination": {...}
}
```

### Test Frontend
Visit: `https://your-frontend.vercel.app`

Should see: Your NexusShop homepage

---

## ⚠️ Common Issues & Solutions

### "Build Failed" - Frontend
**Solution**:
```powershell
cd nexusshop-frontend
npm install
npm run build
```
If build succeeds locally, check Vercel build logs.

### "Application Error" - Backend
**Solution**:
- Check Vercel logs (Runtime Logs)
- Verify MongoDB URI is correct
- Ensure all environment variables are set
- Check CORS_ORIGINS includes frontend URL

### "CORS Error" in Browser
**Solution**:
- Update backend `CORS_ORIGINS` environment variable
- Include: `https://your-frontend.vercel.app`
- Redeploy backend

### "Cannot connect to MongoDB"
**Solution**:
- Verify MongoDB Atlas allows connections from anywhere
- Check database user credentials
- Test connection string format
- Ensure password doesn't contain special characters (or URL-encode them)

---

## 🔧 Configuration Files Needed

### 1. Backend: vercel.json
```json
{
  "version": 2,
  "builds": [
    {
      "src": "run.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "run.py"
    }
  ]
}
```

### 2. Frontend: No changes needed
Vite projects work out of the box on Vercel!

---

## 🎯 Quick Commands Reference

### Deploy Frontend
```powershell
cd nexusshop-frontend
vercel --prod
```

### Deploy Backend
```powershell
cd nexusshop-backend
vercel --prod
```

### View Logs
```powershell
vercel logs [deployment-url]
```

### List Deployments
```powershell
vercel ls
```

---

## 💰 Cost

**FREE Tier Includes**:
- Unlimited deployments
- Automatic HTTPS
- 100GB bandwidth/month
- Custom domains
- Serverless functions

**You won't be charged anything!**

---

## 🎉 Post-Deployment

### Update GitHub Repository
Add deployment URLs to README:

```markdown
## 🌐 Live Demo

- Frontend: https://nexusshop-frontend.vercel.app
- Backend API: https://nexusshop-backend.vercel.app/api/v1/products
```

### Custom Domain (Optional)
1. Go to Vercel project settings
2. Click "Domains"
3. Add your custom domain
4. Follow DNS configuration steps

---

## 📞 Need Help?

- **Vercel Docs**: https://vercel.com/docs
- **Vercel Discord**: https://vercel.com/discord
- **GitHub Issues**: Create an issue in your repo

---

## ✅ Success Checklist

After deployment, verify:
- [ ] Frontend loads without errors
- [ ] Backend health endpoint responds
- [ ] API returns data (even if empty)
- [ ] MongoDB connection works
- [ ] No CORS errors in browser console
- [ ] All pages navigate correctly

---

**Ready to deploy? Start with Step 1: Install Node.js!**

**Questions? Check the troubleshooting section above.**

🚀 **Happy Deploying!**
