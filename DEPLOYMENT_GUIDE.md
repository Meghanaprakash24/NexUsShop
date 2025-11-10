# 🚀 NexusShop Deployment Guide

## Quick Deployment Options

### Option 1: Railway (Recommended - Easiest)

#### Backend Deployment
```bash
# 1. Install Railway CLI
npm install -g @railway/cli

# 2. Login
railway login

# 3. Deploy Backend
cd nexusshop-backend
railway init
railway up

# 4. Add MongoDB Atlas connection string
railway variables set MONGODB_URI=your-connection-string
```

#### Frontend Deployment
```bash
# 1. Deploy to Vercel
cd nexusshop-frontend
npm install -g vercel
vercel login
vercel

# 2. Set environment variables in Vercel dashboard
VITE_API_URL=https://your-backend.railway.app
```

---

### Option 2: Vercel (Backend + Frontend)

#### Backend (Vercel Serverless)
```bash
cd nexusshop-backend
vercel login
vercel

# Configure:
# - Build Command: pip install -r requirements.txt
# - Output Directory: .
# - Install Command: pip install -r requirements.txt
```

#### Frontend
```bash
cd nexusshop-frontend
vercel

# Auto-detected settings work perfectly
```

---

### Option 3: Render (Free Tier Available)

#### Backend
1. Go to https://render.com
2. Connect GitHub repo
3. Create **Web Service**
4. Settings:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn run:app`
   - Environment: Python 3
5. Add environment variables

#### Frontend
1. Create **Static Site**
2. Settings:
   - Build Command: `npm install && npm run build`
   - Publish Directory: `dist`

---

### Option 4: Heroku (Classic)

#### Backend
```bash
# 1. Install Heroku CLI
# Download from: https://devcenter.heroku.com/articles/heroku-cli

# 2. Login
heroku login

# 3. Create app
cd nexusshop-backend
heroku create nexusshop-api

# 4. Add MongoDB
heroku addons:create mongolab:sandbox

# 5. Deploy
git push heroku main

# 6. Set environment variables
heroku config:set SECRET_KEY=your-secret
heroku config:set JWT_SECRET_KEY=your-jwt-secret
```

#### Frontend
```bash
cd nexusshop-frontend
heroku create nexusshop-frontend
heroku buildpacks:set heroku/nodejs

# Deploy
git push heroku main
```

---

## 📋 Pre-Deployment Checklist

### Backend
- [ ] Update `.env` with production values
- [ ] Set `DEBUG=False` for production
- [ ] Configure MongoDB Atlas (free tier)
- [ ] Update `CORS_ORIGINS` with frontend URL
- [ ] Set strong `SECRET_KEY` and `JWT_SECRET_KEY`
- [ ] Test all API endpoints
- [ ] Add `gunicorn` to requirements.txt

### Frontend
- [ ] Update API URL in `.env`
- [ ] Test build: `npm run build`
- [ ] Verify all routes work
- [ ] Check responsive design
- [ ] Test production build locally: `npm run preview`

---

## 🔧 Production Configuration

### Backend `.env` (Production)
```env
FLASK_ENV=production
DEBUG=False
SECRET_KEY=generate-strong-random-key-here
JWT_SECRET_KEY=generate-strong-jwt-key-here

# MongoDB Atlas
MONGODB_URI=mongodb+srv://user:pass@cluster.mongodb.net/nexusshop

# CORS - Update with your frontend URL
CORS_ORIGINS=https://nexusshop.vercel.app

# Optional
REDIS_URL=your-redis-url
```

### Frontend `.env.production`
```env
VITE_API_URL=https://nexusshop-api.railway.app
VITE_APP_NAME=NexusShop
```

---

## 🗄️ MongoDB Atlas Setup (Required)

1. **Sign up**: https://www.mongodb.com/cloud/atlas
2. **Create Cluster**: Choose free tier (M0)
3. **Database Access**: Create user with password
4. **Network Access**: Add IP `0.0.0.0/0` (or specific IPs)
5. **Connect**: Get connection string
6. **Update Backend**: Add to `.env`

---

## 🔐 Security Checklist

- [ ] Use environment variables for all secrets
- [ ] Enable HTTPS (automatic with Vercel/Railway)
- [ ] Set strong SECRET_KEY and JWT_SECRET_KEY
- [ ] Configure proper CORS origins
- [ ] Use MongoDB Atlas IP whitelist
- [ ] Set rate limiting in production
- [ ] Review Flask security best practices

---

## 📊 Deployment Commands Summary

### Railway (Easiest)
```bash
# Backend
cd nexusshop-backend
railway init
railway up

# Frontend
cd nexusshop-frontend
vercel
```

### Vercel (Fast)
```bash
# Both frontend and backend
cd nexusshop-backend && vercel
cd nexusshop-frontend && vercel
```

### Render (Free)
- Use Render dashboard (web interface)
- Connect GitHub repo
- Auto-deploys on push

---

## 🔄 Continuous Deployment

### GitHub Actions (Auto-deploy)

Create `.github/workflows/deploy.yml`:
```yaml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  deploy-backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.ORG_ID }}
          vercel-project-id: ${{ secrets.PROJECT_ID }}
          working-directory: ./nexusshop-backend

  deploy-frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.ORG_ID }}
          vercel-project-id: ${{ secrets.PROJECT_ID }}
          working-directory: ./nexusshop-frontend
```

---

## 🧪 Testing Production Build

### Backend
```bash
cd nexusshop-backend
# Install gunicorn
pip install gunicorn

# Test production server
gunicorn run:app --bind 0.0.0.0:5000
```

### Frontend
```bash
cd nexusshop-frontend
# Build
npm run build

# Preview
npm run preview

# Test at http://localhost:4173
```

---

## 📈 Monitoring & Analytics

### Recommended Tools
- **Sentry** - Error tracking (free tier)
- **LogRocket** - Session replay (frontend)
- **MongoDB Atlas** - Built-in monitoring
- **Vercel Analytics** - Performance metrics
- **Google Analytics** - User analytics

---

## 🆘 Troubleshooting Deployment

### "Build Failed"
- Check requirements.txt syntax
- Verify all dependencies install
- Check Python/Node version compatibility

### "Application Error"
- Check logs: `railway logs` or Vercel dashboard
- Verify environment variables set
- Check MongoDB connection string

### "CORS Error"
- Update `CORS_ORIGINS` in backend `.env`
- Include https:// in frontend URL
- Restart backend after changes

### "502 Bad Gateway"
- Backend not starting correctly
- Check port configuration
- Verify gunicorn is installed

---

## 💰 Cost Estimates

### Free Tier Options
- **Vercel**: Free for personal projects
- **Railway**: $5/month (500 hours free trial)
- **MongoDB Atlas**: Free M0 tier (512MB)
- **Render**: Free tier available

### Paid Options (if needed)
- **Vercel Pro**: $20/month
- **Railway Pro**: $5/month + usage
- **MongoDB Atlas M10**: ~$57/month
- **Render**: $7/month per service

---

## 🎯 Recommended Setup (Free)

**Best Free Stack:**
1. **Frontend**: Vercel (free)
2. **Backend**: Railway (free trial, then $5/mo)
3. **Database**: MongoDB Atlas (free M0)

**Total Cost**: $0 for 500 hours, then $5/month

---

## 📝 Post-Deployment

- [ ] Test all features on live site
- [ ] Set up monitoring and alerts
- [ ] Configure custom domain (optional)
- [ ] Enable HTTPS (usually automatic)
- [ ] Add Google Analytics
- [ ] Set up error tracking (Sentry)
- [ ] Monitor database usage
- [ ] Test on mobile devices
- [ ] Share with users! 🎉

---

## 🔗 Useful Links

- Railway: https://railway.app/
- Vercel: https://vercel.com/
- Render: https://render.com/
- Heroku: https://www.heroku.com/
- MongoDB Atlas: https://www.mongodb.com/cloud/atlas
- Sentry: https://sentry.io/

---

**Need help?** Check service documentation or GitHub issues.

**Ready to deploy?** Start with Railway + Vercel for the easiest setup! 🚀
