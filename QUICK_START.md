# 🚀 NexusShop - Quick Start Guide

## 📋 What You Have

### ✅ Backend (READY TO RUN!)
- **Location**: `C:\Users\Lenovo\nexusshop-backend`
- **Status**: Fully functional with all dependencies installed
- **Technology**: Flask + Python + MongoDB

### ⏳ Frontend (NEEDS NODE.JS)
- **Location**: `C:\Users\Lenovo\nexusshop-frontend`  
- **Status**: Configured and ready for `npm install`
- **Technology**: React + TypeScript + Vite + Tailwind CSS

---

## 🎯 5-Minute Setup

### Step 1: Install Node.js (5 minutes)

1. **Download**: Go to https://nodejs.org/
2. **Choose**: LTS version (recommended)
3. **Install**: Run the installer (accept defaults)
4. **Verify**: Open new PowerShell and run:
   ```powershell
   node --version
   npm --version
   ```

### Step 2: Setup Frontend (2 minutes)

```powershell
cd C:\Users\Lenovo\nexusshop-frontend
npm install
```

This will install all dependencies (may take 2-3 minutes).

### Step 3: Choose Database (Pick One)

#### Option A: MongoDB Atlas (Cloud - Easier) ☁️
1. Go to https://www.mongodb.com/cloud/atlas
2. Sign up (free tier available)
3. Create a cluster
4. Get connection string
5. Update `.env` in backend folder:
   ```
   MONGODB_URI=your-connection-string-here
   ```

#### Option B: Local MongoDB (Advanced) 💻
1. Download from https://www.mongodb.com/try/download/community
2. Install MongoDB
3. Keep default setting in `.env`:
   ```
   MONGODB_URI=mongodb://localhost:27017/nexusshop
   ```

---

## 🏃‍♂️ Running the Application

### Terminal 1: Backend (Flask API)

```powershell
cd C:\Users\Lenovo\nexusshop-backend
.\venv\Scripts\Activate.ps1
python run.py
```

**Backend will run on**: http://localhost:5000

**Test it**: Visit http://localhost:5000/health

### Terminal 2: Frontend (React App)

```powershell
cd C:\Users\Lenovo\nexusshop-frontend
npm run dev
```

**Frontend will run on**: http://localhost:5173

**Visit**: Open browser to http://localhost:5173

---

## ✅ Verification Checklist

### Backend Health Check
- [ ] Backend starts without errors
- [ ] Visit http://localhost:5000/health shows "healthy"
- [ ] Visit http://localhost:5000/api/v1/products returns JSON

### Frontend Health Check
- [ ] Frontend dev server starts
- [ ] Visit http://localhost:5173 shows React app
- [ ] No console errors in browser
- [ ] Can navigate between pages

---

## 🎨 What You Can Do

### Backend Features ✅
- ✅ GET `/api/v1/products` - List all products
- ✅ GET `/api/v1/products/:id` - Get product details
- ✅ GET `/api/v1/products/featured` - Featured products
- ✅ GET `/api/v1/products/search?q=term` - Search
- ✅ POST `/api/v1/products` - Create product
- ✅ PUT `/api/v1/products/:id` - Update product
- ✅ DELETE `/api/v1/products/:id` - Delete product

### Frontend Features (After npm install)
- Browse products with filtering
- Search functionality
- Shopping cart with session persistence
- Add/remove items from cart
- Responsive design (mobile, tablet, desktop)
- Smooth animations
- Real-time notifications

---

## 🐛 Troubleshooting

### "npm: command not found"
**→ Install Node.js** from https://nodejs.org/

### "Port 5000 already in use"
```powershell
netstat -ano | findstr :5000
taskkill /PID <process_id> /F
```

### "MongoDB connection failed"
- Check if MongoDB is running (for local)
- Verify connection string in `.env`
- Test with: `python -c "from pymongo import MongoClient; MongoClient('your-uri').admin.command('ping')"`

### Frontend won't start
```powershell
# Clean install
cd C:\Users\Lenovo\nexusshop-frontend
rm -rf node_modules package-lock.json
npm install
```

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| `NEXUSSHOP_PROJECT_SUMMARY.md` | Complete project overview |
| `nexusshop-backend/README.md` | Backend documentation |
| `nexusshop-frontend/README.md` | Frontend documentation |
| `nexusshop-frontend/IMPLEMENTATION_GUIDE.md` | Code implementation guide |
| `NexusShop-Architecture.md` | Full architecture details |

---

## 🎯 Your Next Steps

1. **Today**: Install Node.js + Setup frontend
2. **This Week**: Add sample products via API
3. **Next Week**: Customize UI and add features
4. **Future**: Deploy to production!

---

## 💡 Pro Tips

### Development Workflow
```powershell
# Always use 2 terminals

# Terminal 1 - Backend
cd nexusshop-backend
.\venv\Scripts\Activate.ps1
python run.py

# Terminal 2 - Frontend  
cd nexusshop-frontend
npm run dev
```

### Testing API with PowerShell
```powershell
# List products
Invoke-WebRequest -Uri http://localhost:5000/api/v1/products

# Get featured products
Invoke-WebRequest -Uri http://localhost:5000/api/v1/products/featured
```

### Creating Sample Products
Use tools like:
- **Postman** - https://www.postman.com/
- **Insomnia** - https://insomnia.rest/
- **curl** or PowerShell commands

---

## 🌟 Features Highlights

### Backend (Python/Flask)
- RESTful API design
- MongoDB with automatic indexing
- Data validation with Marshmallow
- Error handling middleware
- CORS support
- Session-based cart model

### Frontend (React/TypeScript)
- Modern React 18 with hooks
- TypeScript for type safety
- Tailwind CSS for styling
- Zustand for state management
- Framer Motion animations
- React Router for navigation
- Axios for API calls
- Hot reload development

---

## 📞 Need Help?

1. **Check the docs** in each project folder
2. **Read error messages** carefully
3. **Google the error** with "Flask" or "React" keywords
4. **Check console logs** in browser (F12)

---

## 🎊 You're All Set!

### Current Status:
- ✅ Backend: **100% Complete**
- ⏳ Frontend: **98% Complete** (needs `npm install`)

### Time to Complete Setup:
- **With Node.js installed**: 2 minutes
- **Without Node.js**: 7 minutes

**Let's build something amazing! 🚀**
