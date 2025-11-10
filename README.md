# 🛍️ NexusShop - Modern E-Commerce Platform

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Backend: Flask](https://img.shields.io/badge/Backend-Flask-green.svg)](https://flask.palletsprojects.com/)
[![Frontend: React](https://img.shields.io/badge/Frontend-React-61DAFB.svg)](https://reactjs.org/)
[![Database: MongoDB](https://img.shields.io/badge/Database-MongoDB-47A248.svg)](https://www.mongodb.com/)

A full-stack e-commerce platform built with Flask, React, TypeScript, and MongoDB. Features session-based shopping cart, responsive design, and modern UI/UX.

## 🌟 Live Demo

- **Frontend**: [Coming Soon]
- **Backend API**: [Coming Soon]
- **Documentation**: [View Docs](./QUICK_START.md)

## 📸 Screenshots

[Screenshots coming soon after deployment]

## ✨ Features

### Backend (Flask + Python)
- ✅ RESTful API with Flask
- ✅ MongoDB Atlas integration
- ✅ Product management (CRUD)
- ✅ Session-based cart
- ✅ Advanced filtering & search
- ✅ Data validation with Marshmallow
- ✅ JWT authentication ready
- ✅ CORS support
- ✅ Rate limiting

### Frontend (React + TypeScript)
- ✅ Modern React 18 with hooks
- ✅ TypeScript for type safety
- ✅ Tailwind CSS styling
- ✅ Zustand state management
- ✅ Framer Motion animations
- ✅ Shopping cart with persistence
- ✅ Responsive design
- ✅ Optimistic UI updates
- ✅ Toast notifications

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- MongoDB Atlas account (or local MongoDB)

### Backend Setup

```bash
cd nexusshop-backend
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows
pip install -r requirements.txt
python run.py
```

Backend runs on: **http://localhost:5000**

### Frontend Setup

```bash
cd nexusshop-frontend
npm install
npm run dev
```

Frontend runs on: **http://localhost:5173**

## 📁 Project Structure

```
NexusShop/
├── nexusshop-backend/       # Flask REST API
│   ├── app/
│   │   ├── api/v1/          # API endpoints
│   │   ├── models/          # Data models
│   │   ├── services/        # Business logic
│   │   ├── schemas/         # Validation schemas
│   │   └── utils/           # Utilities
│   ├── requirements.txt
│   └── run.py
│
├── nexusshop-frontend/      # React SPA
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── pages/           # Page components
│   │   ├── store/           # Zustand stores
│   │   ├── services/        # API services
│   │   └── types/           # TypeScript types
│   ├── package.json
│   └── vite.config.ts
│
└── Documentation files...
```

## 🛠️ Tech Stack

### Backend
- **Framework**: Flask 3.0
- **Database**: MongoDB Atlas
- **ODM**: PyMongo
- **Validation**: Marshmallow
- **Auth**: Flask-JWT-Extended
- **CORS**: Flask-CORS

### Frontend
- **Framework**: React 18
- **Language**: TypeScript
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **State Management**: Zustand
- **HTTP Client**: Axios
- **Animations**: Framer Motion
- **Notifications**: React Hot Toast
- **Icons**: Lucide React

### Database
- **Primary**: MongoDB Atlas
- **Caching**: Redis (optional)

## 📚 Documentation

- [Quick Start Guide](./QUICK_START.md) - Get started in 5 minutes
- [Project Summary](./NEXUSSHOP_PROJECT_SUMMARY.md) - Complete overview
- [Deployment Guide](./DEPLOYMENT_GUIDE.md) - Deploy to production
- [Backend Docs](./nexusshop-backend/README.md) - Backend API documentation
- [Frontend Docs](./nexusshop-frontend/README.md) - Frontend guide
- [Architecture](./NexusShop-Architecture.md) - System architecture

## 🎯 API Endpoints

### Products
```
GET    /api/v1/products          - List products
GET    /api/v1/products/:id      - Get product
GET    /api/v1/products/featured - Featured products
GET    /api/v1/products/search   - Search products
POST   /api/v1/products          - Create product
PUT    /api/v1/products/:id      - Update product
DELETE /api/v1/products/:id      - Delete product
```

### Cart (Coming Soon)
```
GET    /api/v1/cart              - Get cart
POST   /api/v1/cart/items        - Add to cart
PUT    /api/v1/cart/items/:id    - Update item
DELETE /api/v1/cart/items/:id    - Remove item
```

## 🔧 Configuration

### Backend (.env)
```env
MONGODB_URI=your-mongodb-connection-string
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
CORS_ORIGINS=http://localhost:5173
```

### Frontend (.env)
```env
VITE_API_URL=http://localhost:5000
VITE_APP_NAME=NexusShop
```

## 🚀 Deployment

### Recommended Stack (Free)
- **Frontend**: Vercel (Free)
- **Backend**: Railway ($5/month after trial)
- **Database**: MongoDB Atlas (Free M0)

See [DEPLOYMENT_GUIDE.md](./DEPLOYMENT_GUIDE.md) for detailed instructions.

## 🧪 Testing

### Backend
```bash
cd nexusshop-backend
pytest
```

### Frontend
```bash
cd nexusshop-frontend
npm test
```

## 📊 Features Roadmap

### Phase 1 (Current) ✅
- [x] Product management
- [x] Shopping cart
- [x] Session persistence
- [x] Responsive design

### Phase 2 (In Progress) 🚧
- [ ] User authentication
- [ ] Checkout process
- [ ] Order management
- [ ] Payment integration

### Phase 3 (Planned) 📋
- [ ] Product reviews
- [ ] Wishlist
- [ ] Email notifications
- [ ] Admin dashboard

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Authors

- **Meghanaprakash24** - [GitHub Profile](https://github.com/Meghanaprakash24)

## 🙏 Acknowledgments

- Flask and React communities
- MongoDB Atlas for free tier
- Tailwind CSS for amazing styling
- All contributors and supporters

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**⭐ Star this repo if you find it helpful!**

**Made with ❤️ using Flask, React, and MongoDB**
