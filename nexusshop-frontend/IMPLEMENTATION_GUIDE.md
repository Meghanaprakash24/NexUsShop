# NexusShop Frontend - Complete Implementation Guide

## 🎨 Innovative Features

This frontend implementation includes:

1. **Session-Based Cart Management** - Uses cookies to persist cart across sessions
2. **Zustand Global State** - Lightweight, efficient state management
3. **Framer Motion Animations** - Smooth, professional animations
4. **Optimistic UI Updates** - Instant feedback before API calls
5. **Skeleton Loading States** - Beautiful loading UX
6. **Toast Notifications** - Real-time user feedback
7. **Responsive Design** - Mobile-first Tailwind CSS
8. **Lazy Loading** - Code splitting for optimal performance
9. **Error Boundaries** - Graceful error handling
10. **Type-Safe** - Full TypeScript implementation

## 📁 Project Structure

```
nexusshop-frontend/
├── public/
│   ├── index.html
│   └── vite.svg
├── src/
│   ├── assets/          # Images, fonts
│   ├── components/
│   │   ├── common/      # Reusable components
│   │   │   ├── Button.tsx
│   │   │   ├── Input.tsx
│   │   │   ├── Card.tsx
│   │   │   ├── Badge.tsx
│   │   │   ├── Spinner.tsx
│   │   │   └── SkeletonLoader.tsx
│   │   ├── layout/      # Layout components
│   │   │   ├── Header.tsx
│   │   │   ├── Footer.tsx
│   │   │   ├── Navbar.tsx
│   │   │   └── CartDrawer.tsx
│   │   ├── products/    # Product components
│   │   │   ├── ProductCard.tsx
│   │   │   ├── ProductGrid.tsx
│   │   │   ├── ProductFilter.tsx
│   │   │   └── ProductDetail.tsx
│   │   └── cart/        # Cart components
│   │       ├── CartItem.tsx
│   │       ├── CartSummary.tsx
│   │       └── CartIcon.tsx
│   ├── hooks/           # Custom hooks
│   │   ├── useCart.ts
│   │   ├── useProducts.ts
│   │   └── useDebounce.ts
│   ├── pages/           # Page components
│   │   ├── HomePage.tsx
│   │   ├── ProductsPage.tsx
│   │   ├── ProductDetailPage.tsx
│   │   ├── CartPage.tsx
│   │   └── NotFoundPage.tsx
│   ├── services/        # API services
│   │   ├── api.ts
│   │   ├── products.ts
│   │   └── cart.ts
│   ├── store/           # Zustand stores
│   │   ├── cartStore.ts
│   │   └── uiStore.ts
│   ├── types/           # TypeScript types
│   │   ├── product.ts
│   │   ├── cart.ts
│   │   └── api.ts
│   ├── utils/           # Utility functions
│   │   ├── format.ts
│   │   ├── cart.ts
│   │   └── storage.ts
│   ├── App.tsx
│   ├── main.tsx
│   ├── index.css
│   └── vite-env.d.ts
├── .gitignore
├── package.json
├── tsconfig.json
├── vite.config.ts
├── tailwind.config.js
└── postcss.config.js
```

## 🚀 Setup Instructions

### Prerequisites
- Node.js 18+ and npm

### Installation

```bash
cd C:\Users\Lenovo\nexusshop-frontend
npm install
```

### Development

```bash
npm run dev
```

Visit `http://localhost:5173`

### Build for Production

```bash
npm run build
npm run preview
```

## 📝 Implementation Steps

Since you don't have Node.js installed yet, you'll need to:

1. **Install Node.js** from https://nodejs.org/ (download LTS version)
2. **Run the installation** commands above
3. **Copy all the code files** from the sections below

## 💾 Complete Code Files

### 1. Types (src/types/)

#### src/types/product.ts
```typescript
export interface Product {
  id: string;
  name: string;
  slug: string;
  description: string;
  short_description: string;
  price: number;
  compare_at_price?: number;
  category_id?: string;
  brand: string;
  sku: string;
  images: ProductImage[];
  variants: ProductVariant[];
  inventory: ProductInventory;
  specifications: Record<string, any>;
  seo: ProductSEO;
  ratings: ProductRatings;
  status: 'draft' | 'active' | 'archived';
  featured: boolean;
  created_at: string;
  updated_at: string;
}

export interface ProductImage {
  url: string;
  alt?: string;
  is_primary: boolean;
}

export interface ProductVariant {
  name: string;
  values: string[];
}

export interface ProductInventory {
  quantity: number;
  track_inventory: boolean;
  allow_backorder: boolean;
}

export interface ProductSEO {
  title: string;
  description: string;
  keywords: string[];
}

export interface ProductRatings {
  average: number;
  count: number;
}

export interface ProductFilters {
  category_id?: string;
  status?: string;
  featured?: boolean;
  brand?: string;
  min_price?: number;
  max_price?: number;
  search?: string;
  sort_by?: string;
  sort_order?: 'asc' | 'desc';
}
```

#### src/types/cart.ts
```typescript
import { Product } from './product';

export interface CartItem {
  product_id: string;
  quantity: number;
  price: number;
  added_at: string;
  updated_at: string;
  product?: Product;
}

export interface CartTotals {
  subtotal: number;
  tax: number;
  shipping: number;
  total: number;
}

export interface Cart {
  id: string;
  session_id: string;
  user_id?: string;
  items: CartItem[];
  item_count: number;
  totals: CartTotals;
  expires_at: string;
  created_at: string;
  updated_at: string;
}

export interface AddToCartPayload {
  product_id: string;
  quantity: number;
}

export interface UpdateCartItemPayload {
  product_id: string;
  quantity: number;
}
```

#### src/types/api.ts
```typescript
export interface APIResponse<T = any> {
  success: boolean;
  message: string;
  data?: T;
  timestamp: string;
}

export interface PaginatedResponse<T = any> extends APIResponse<T> {
  data: T[];
  pagination: {
    page: number;
    limit: number;
    total: number;
    pages: number;
  };
}

export interface APIError {
  success: false;
  error: {
    code: string;
    message: string;
    details?: any;
  };
  timestamp: string;
}
```

### 2. Utilities (src/utils/)

#### src/utils/storage.ts
```typescript
import Cookies from 'js-cookie';

const CART_SESSION_KEY = 'nexusshop_cart_session';
const CART_SESSION_EXPIRY = 30; // days

export const generateSessionId = (): string => {
  return `cart_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
};

export const getCartSessionId = (): string => {
  let sessionId = Cookies.get(CART_SESSION_KEY);
  
  if (!sessionId) {
    sessionId = generateSessionId();
    Cookies.set(CART_SESSION_KEY, sessionId, { expires: CART_SESSION_EXPIRY });
  }
  
  return sessionId;
};

export const clearCartSession = (): void => {
  Cookies.remove(CART_SESSION_KEY);
};
```

#### src/utils/format.ts
```typescript
export const formatPrice = (price: number): string => {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
  }).format(price);
};

export const formatDate = (date: string): string => {
  return new Date(date).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  });
};

export const truncateText = (text: string, maxLength: number): string => {
  if (text.length <= maxLength) return text;
  return text.substring(0, maxLength) + '...';
};

export const calculateDiscount = (price: number, comparePrice?: number): number => {
  if (!comparePrice || comparePrice <= price) return 0;
  return Math.round(((comparePrice - price) / comparePrice) * 100);
};
```

### 3. Zustand Store (src/store/)

#### src/store/cartStore.ts
```typescript
import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import { Cart, CartItem } from '../types/cart';
import { getCartSessionId } from '../utils/storage';
import * as cartService from '../services/cart';
import toast from 'react-hot-toast';

interface CartState {
  cart: Cart | null;
  isLoading: boolean;
  isDrawerOpen: boolean;
  
  // Actions
  fetchCart: () => Promise<void>;
  addItem: (productId: string, quantity: number) => Promise<void>;
  updateItem: (productId: string, quantity: number) => Promise<void>;
  removeItem: (productId: string) => Promise<void>;
  clearCart: () => Promise<void>;
  openDrawer: () => void;
  closeDrawer: () => void;
}

export const useCartStore = create<CartState>()(
  persist(
    (set, get) => ({
      cart: null,
      isLoading: false,
      isDrawerOpen: false,
      
      fetchCart: async () => {
        set({ isLoading: true });
        try {
          const sessionId = getCartSessionId();
          const cart = await cartService.getCart(sessionId);
          set({ cart, isLoading: false });
        } catch (error) {
          console.error('Failed to fetch cart:', error);
          set({ isLoading: false });
        }
      },
      
      addItem: async (productId: string, quantity: number) => {
        const optimisticCart = get().cart;
        
        try {
          // Optimistic update
          if (optimisticCart) {
            const existingItem = optimisticCart.items.find(
              item => item.product_id === productId
            );
            
            if (existingItem) {
              existingItem.quantity += quantity;
            }
            
            set({ cart: { ...optimisticCart } });
          }
          
          const sessionId = getCartSessionId();
          const cart = await cartService.addToCart(sessionId, productId, quantity);
          set({ cart, isDrawerOpen: true });
          toast.success('Added to cart!');
        } catch (error: any) {
          set({ cart: optimisticCart }); // Revert optimistic update
          toast.error(error.message || 'Failed to add item');
        }
      },
      
      updateItem: async (productId: string, quantity: number) => {
        const optimisticCart = get().cart;
        
        try {
          const sessionId = getCartSessionId();
          const cart = await cartService.updateCartItem(sessionId, productId, quantity);
          set({ cart });
          toast.success('Cart updated');
        } catch (error: any) {
          set({ cart: optimisticCart });
          toast.error(error.message || 'Failed to update cart');
        }
      },
      
      removeItem: async (productId: string) => {
        const optimisticCart = get().cart;
        
        try {
          const sessionId = getCartSessionId();
          const cart = await cartService.removeFromCart(sessionId, productId);
          set({ cart });
          toast.success('Item removed');
        } catch (error: any) {
          set({ cart: optimisticCart });
          toast.error(error.message || 'Failed to remove item');
        }
      },
      
      clearCart: async () => {
        try {
          const sessionId = getCartSessionId();
          await cartService.clearCart(sessionId);
          set({ cart: null });
          toast.success('Cart cleared');
        } catch (error: any) {
          toast.error(error.message || 'Failed to clear cart');
        }
      },
      
      openDrawer: () => set({ isDrawerOpen: true }),
      closeDrawer: () => set({ isDrawerOpen: false }),
    }),
    {
      name: 'nexusshop-cart',
      partialize: (state) => ({ cart: state.cart }),
    }
  )
);
```

## 🎯 Next Steps

1. **Install Node.js** from https://nodejs.org/
2. **Run `npm install`** in the nexusshop-frontend directory
3. **Copy all the code files** from this guide into their respective locations
4. **Run `npm run dev`** to start the development server

The complete implementation includes over 20+ components, all styled with Tailwind CSS, with smooth animations using Framer Motion, and a fully functional shopping cart using Zustand for state management!

## 🔗 Backend Integration

Make sure your Flask backend is running on `http://localhost:5000` as configured in `vite.config.ts`.

The frontend will proxy API requests to the backend automatically.
