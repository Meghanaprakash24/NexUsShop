# NexusShop Backend API

Flask-based RESTful API for NexusShop e-commerce platform.

## Features

- **Product Management**: Full CRUD operations for products
- **MongoDB Atlas**: Cloud-based NoSQL database
- **RESTful API**: Clean and consistent API design
- **Validation**: Request validation with Marshmallow
- **Error Handling**: Comprehensive error handling
- **Pagination**: Efficient data pagination
- **Search & Filtering**: Full-text search and advanced filtering
- **CORS Support**: Cross-origin resource sharing enabled

## Tech Stack

- **Flask 3.0**: Web framework
- **MongoDB**: NoSQL database (via PyMongo)
- **Marshmallow**: Data validation and serialization
- **Flask-CORS**: Cross-origin support
- **Flask-JWT-Extended**: JWT authentication (ready)
- **Flask-Bcrypt**: Password hashing (ready)

## Project Structure

```
nexusshop-backend/
├── app/
│   ├── __init__.py           # Application factory
│   ├── config.py             # Configuration
│   ├── extensions.py         # Flask extensions
│   ├── api/
│   │   └── v1/
│   │       ├── products.py   # Product endpoints
│   │       └── __init__.py
│   ├── database/
│   │   ├── db.py            # Database connection
│   │   └── __init__.py
│   ├── models/
│   │   ├── product.py       # Product model
│   │   └── __init__.py
│   ├── schemas/
│   │   ├── product_schema.py # Validation schemas
│   │   └── __init__.py
│   ├── services/
│   │   ├── product_service.py # Business logic
│   │   └── __init__.py
│   ├── middleware/
│   │   ├── error_handlers.py # Error handlers
│   │   └── __init__.py
│   └── utils/
│       ├── helpers.py       # Helper functions
│       └── __init__.py
├── tests/                   # Test files
├── migrations/              # Database migrations
├── run.py                   # Entry point
├── requirements.txt         # Dependencies
├── requirements-dev.txt     # Dev dependencies
├── .env.example            # Environment variables template
└── README.md               # This file
```

## Setup Instructions

### 1. Prerequisites

- Python 3.11 or higher
- MongoDB Atlas account (or local MongoDB)
- pip (Python package manager)

### 2. Clone or Create Project

The project structure has been created in `C:\Users\Lenovo\nexusshop-backend`

### 3. Create Virtual Environment

```powershell
cd C:\Users\Lenovo\nexusshop-backend
python -m venv venv
venv\Scripts\activate
```

### 4. Install Dependencies

```powershell
pip install -r requirements-dev.txt
```

### 5. Configure Environment Variables

Copy `.env.example` to `.env`:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and update with your MongoDB connection details:

```env
# MongoDB Configuration
MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/nexusshop?retryWrites=true&w=majority
MONGODB_DB_NAME=nexusshop

# JWT Configuration
JWT_SECRET_KEY=your-secret-key-change-this

# Other settings...
```

### 6. Initialize Database (Optional)

```powershell
flask init-db
flask create-indexes
```

### 7. Run the Application

```powershell
python run.py
```

Or using Flask CLI:

```powershell
flask run
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Health Check

```
GET /health
GET /
```

### Products

#### List Products
```
GET /api/v1/products

Query Parameters:
- page: Page number (default: 1)
- limit: Items per page (default: 20, max: 100)
- category_id: Filter by category
- status: Filter by status (draft, active, archived)
- featured: Filter featured products (true/false)
- brand: Filter by brand
- min_price: Minimum price
- max_price: Maximum price
- search: Full-text search
- sort_by: Sort field (created_at, price, name, ratings.average)
- sort_order: Sort order (asc, desc)
```

#### Get Single Product
```
GET /api/v1/products/:id
GET /api/v1/products/slug/:slug
```

#### Create Product (Admin)
```
POST /api/v1/products

Body:
{
  "name": "Product Name",
  "description": "Product description",
  "price": 99.99,
  "category_id": "category_id_here",
  "brand": "Brand Name",
  "sku": "SKU-123",
  "images": [
    {
      "url": "https://example.com/image.jpg",
      "alt": "Product image",
      "is_primary": true
    }
  ],
  "inventory": {
    "quantity": 100,
    "track_inventory": true
  },
  "status": "active"
}
```

#### Update Product (Admin)
```
PUT /api/v1/products/:id

Body: (partial update supported)
{
  "name": "Updated Name",
  "price": 89.99
}
```

#### Delete Product (Admin)
```
DELETE /api/v1/products/:id
```

#### Additional Endpoints
```
GET /api/v1/products/featured
GET /api/v1/products/search?q=query
GET /api/v1/products/category/:category_id
```

## Response Format

### Success Response
```json
{
  "success": true,
  "message": "Operation successful",
  "data": { ... },
  "timestamp": "2025-11-10T07:46:53Z"
}
```

### Error Response
```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Error message",
    "details": { ... }
  },
  "timestamp": "2025-11-10T07:46:53Z"
}
```

### Paginated Response
```json
{
  "success": true,
  "message": "Success",
  "data": [ ... ],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 150,
    "pages": 8
  },
  "timestamp": "2025-11-10T07:46:53Z"
}
```

## Testing

### Run Tests
```powershell
pytest
```

### Run Tests with Coverage
```powershell
pytest --cov=app tests/
```

## Development

### Code Formatting
```powershell
black app/
```

### Linting
```powershell
flake8 app/
```

## MongoDB Atlas Setup

1. Create a free account at [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)
2. Create a new cluster
3. Create a database user
4. Whitelist your IP address (or use 0.0.0.0/0 for development)
5. Get your connection string
6. Update `MONGODB_URI` in `.env`

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| FLASK_ENV | Environment (development/production) | development |
| SECRET_KEY | Flask secret key | (required) |
| MONGODB_URI | MongoDB connection string | (required) |
| MONGODB_DB_NAME | Database name | nexusshop |
| JWT_SECRET_KEY | JWT secret key | (required) |
| HOST | Server host | 0.0.0.0 |
| PORT | Server port | 5000 |
| DEBUG | Debug mode | True |

## Next Steps

1. **Authentication**: Implement user authentication and JWT middleware
2. **Authorization**: Add role-based access control (admin routes)
3. **Categories**: Implement category management
4. **Orders**: Implement order management
5. **Cart**: Implement shopping cart functionality
6. **Reviews**: Implement product reviews
7. **Testing**: Write comprehensive unit and integration tests
8. **Documentation**: Add Swagger/OpenAPI documentation
9. **Deployment**: Deploy to production (AWS/Heroku/Railway)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

MIT License

## Support

For issues and questions, please create an issue in the repository.

---

**Built with ❤️ for NexusShop E-Commerce Platform**
