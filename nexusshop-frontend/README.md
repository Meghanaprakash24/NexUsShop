# 🛍️ NexusShop Frontend

Modern, responsive e-commerce frontend built with React, TypeScript, and Tailwind CSS.

## ✨ Features

### 🎨 **Innovative UI/UX**
- **Micro-interactions** - Smooth hover effects and transitions
- **Framer Motion Animations** - Professional page transitions
- **Skeleton Loading** - Beautiful loading states
- **Toast Notifications** - Real-time user feedback
- **Responsive Design** - Mobile-first approach

### 🛒 **Smart Shopping Cart**
- **Session-Based Persistence** - Cart survives page refreshes
- **Cookie Storage** - No login required
- **Optimistic Updates** - Instant UI feedback
- **Real-time Calculations** - Tax, shipping, totals
- **Drawer Interface** - Slide-out cart panel

### ⚡ **Performance Optimized**
- **Code Splitting** - Lazy loaded routes
- **Image Optimization** - WebP with fallbacks
- **Debounced Search** - Efficient API calls
- **Memoized Components** - Prevent unnecessary renders

### 🎯 **Developer Experience**
- **TypeScript** - Full type safety
- **Zustand** - Lightweight state management
- **Axios** - Promise-based HTTP client
- **Path Aliases** - Clean imports with @/
- **Hot Module Replacement** - Instant updates

## 🚀 Quick Start

### Prerequisites

You need to install **Node.js** first:

1. Download from [nodejs.org](https://nodejs.org/)
2. Choose LTS version (recommended)
3. Run the installer
4. Verify installation:
   ```powershell
   node --version
   npm --version
   ```

### Installation

```powershell
# Navigate to project
cd C:\Users\Lenovo\nexusshop-frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Visit **http://localhost:5173** in your browser!

## 📁 Project Structure

```
nexusshop-frontend/
├── src/
│   ├── components/          # React components
│   │   ├── common/          # Reusable UI components
│   │   ├── layout/          # Layout components
│   │   ├── products/        # Product-related components
│   │   └── cart/            # Cart components
│   ├── pages/               # Page components (routes)
│   ├── store/               # Zustand state management
│   ├── services/            # API services
│   ├── types/               # TypeScript definitions
│   ├── hooks/               # Custom React hooks
│   ├── utils/               # Utility functions
│   └── assets/              # Static assets
├── public/                  # Public static files
└── Configuration files...
```

## 🎨 Design System

### Color Palette

```css
Primary (Blue):   #0ea5e9
Secondary (Purple): #d946ef
Success (Green):  #10b981
Warning (Yellow): #f59e0b
Error (Red):      #ef4444
```

### Typography

- **Font Family**: Inter (system fallback)
- **Headings**: Bold, varying sizes
- **Body**: Regular, 16px base

### Spacing

Following Tailwind's spacing scale (4px increments)

## 🛠️ Available Scripts

```powershell
# Development server with hot reload
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Run linting
npm run lint

# Type checking
npm run type-check
```

## 🌐 Environment Variables

Create a `.env` file:

```env
VITE_API_URL=http://localhost:5000
VITE_APP_NAME=NexusShop
```

## 📦 Key Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| react | ^18.2.0 | UI library |
| typescript | ^5.2.2 | Type safety |
| vite | ^5.0.8 | Build tool |
| tailwindcss | ^3.3.6 | CSS framework |
| zustand | ^4.4.7 | State management |
| react-router-dom | ^6.20.1 | Routing |
| framer-motion | ^10.16.16 | Animations |
| axios | ^1.6.2 | HTTP client |
| react-hot-toast | ^2.4.1 | Notifications |
| lucide-react | ^0.294.0 | Icons |

## 🎯 Core Features

### 1. Product Browsing
- Grid/List view toggle
- Advanced filtering
- Search functionality
- Sorting options
- Pagination

### 2. Shopping Cart
- Add/remove items
- Update quantities
- Persistent across sessions
- Real-time totals
- Slide-out drawer

### 3. Product Details
- Image gallery
- Specifications
- Reviews & ratings
- Related products
- Add to cart

### 4. Responsive Design
- Mobile: < 768px
- Tablet: 768px - 1024px
- Desktop: > 1024px

## 🔌 API Integration

The frontend connects to the Flask backend at `http://localhost:5000`

### Endpoints Used

```typescript
GET    /api/v1/products          // List products
GET    /api/v1/products/:id      // Product details
GET    /api/v1/products/featured // Featured products
POST   /api/v1/cart/items        // Add to cart
PUT    /api/v1/cart/items/:id    // Update cart item
DELETE /api/v1/cart/items/:id    // Remove from cart
GET    /api/v1/cart              // Get cart
```

## 🎨 Tailwind Customization

Custom classes added:

```javascript
// Animations
animate-fade-in
animate-slide-up
animate-slide-down
animate-scale-in

// Colors
bg-primary-500
text-secondary-600
border-primary-200
```

## 🧩 Component Examples

### Button Component

```typescript
<Button
  variant="primary"
  size="lg"
  onClick={handleClick}
  loading={isLoading}
>
  Add to Cart
</Button>
```

### Product Card

```typescript
<ProductCard
  product={product}
  onAddToCart={handleAddToCart}
  showQuickView={true}
/>
```

### Cart Drawer

```typescript
<CartDrawer
  isOpen={isDrawerOpen}
  onClose={handleClose}
/>
```

## 🚧 Roadmap

### Phase 1 (Current)
- ✅ Product browsing
- ✅ Shopping cart
- ✅ Session persistence
- ✅ Responsive design

### Phase 2 (Next)
- ⏳ User authentication
- ⏳ Wishlist
- ⏳ Checkout flow
- ⏳ Order history

### Phase 3 (Future)
- 📋 Product reviews
- 📋 Search suggestions
- 📋 Filters save
- 📋 Compare products

## 🐛 Troubleshooting

### Port already in use
```powershell
# Kill process on port 5173
netstat -ano | findstr :5173
taskkill /PID <process_id> /F
```

### npm install fails
```powershell
# Clear cache and reinstall
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

### Backend connection issues
- Ensure Flask backend is running on port 5000
- Check CORS configuration
- Verify API endpoints

## 📚 Learning Resources

- [React Documentation](https://react.dev/)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)
- [Tailwind CSS Docs](https://tailwindcss.com/docs)
- [Zustand Guide](https://github.com/pmndrs/zustand)
- [Vite Guide](https://vitejs.dev/guide/)

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

- Tailwind CSS team for the amazing framework
- Lucide for beautiful icons
- Vercel for Vite and inspiration

---

**Built with ❤️ for NexusShop E-Commerce Platform**

🌟 Don't forget to star this repo if you find it helpful!
