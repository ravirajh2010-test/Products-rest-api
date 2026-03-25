# Products REST API

A FastAPI-based REST API for managing products with PostgreSQL database, featuring comprehensive CRUD operations, pagination, filtering, and soft deletes.

## 🚀 Tech Stack

- **Python**: 3.12
- **Framework**: FastAPI (latest)
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Migrations**: Alembic
- **Testing**: Pytest
- **Documentation**: Swagger UI / OpenAPI

## 📋 Features

- ✅ Create products (admin only)
- ✅ List products with pagination and filtering
- ✅ Get product by ID
- ✅ Update product (admin only)
- ✅ Soft delete products (admin only)
- ✅ Filter by category, name search, price range
- ✅ Pagination with limit/offset
- ✅ Soft delete with is_deleted flag
- ✅ Product timestamps (created_at, updated_at)
- ✅ SKU uniqueness validation
- ✅ Stock management and availability tracking
- ✅ Automatic API documentation (Swagger UI)
- ✅ Comprehensive test suite
- ✅ Connection pooling

## 📦 Database Schema

### Products Table

| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Primary key |
| name | String(255) | Product name (required) |
| category | String(100) | Product category (required) |
| description | Text | Product description |
| thumbnail_url | String(500) | Product image URL |
| price | Float | Product price (required, > 0) |
| discount | Float | Discount percentage (0-100) |
| sku | String(100) | Stock Keeping Unit (unique, required) |
| stock_quantity | Integer | Available quantity |
| is_available | Boolean | Availability status |
| is_deleted | Boolean | Soft delete flag |
| created_at | DateTime | Creation timestamp |
| updated_at | DateTime | Last update timestamp |

## 🔧 Setup Instructions

### 1. Prerequisites

- Python 3.12
- PostgreSQL 12+
- Git (optional)

### 2. Clone and Install

```bash
# Clone repository (if applicable)
cd products-rest-api

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Database Setup

```bash
# Start PostgreSQL using Docker
docker-compose up -d

# Copy .env.example to .env and update if needed
cp .env.example .env

# Run migrations (create tables)
alembic upgrade head
```

### 4. Run Application

```bash
# Development server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Or use the entry point
python app/main.py
```

The API will be available at:
- **Base URL**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/docs
- **ReDoc**: http://localhost:8000/api/redoc
- **Health Check**: http://localhost:8000/health

## 📚 API Endpoints

### Base URL
```
http://example.com/api/v1
```

### Endpoints

#### 1. Create Product
```
POST /products
Header: x-admin-token: admin-secret-token
```

**Request Body:**
```json
{
  "name": "Laptop",
  "category": "Electronics",
  "description": "High-performance laptop",
  "thumbnail_url": "https://example.com/laptop.jpg",
  "price": 999.99,
  "discount": 10.0,
  "sku": "LAPTOP-001",
  "stock_quantity": 50,
  "is_available": true
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "name": "Laptop",
  "category": "Electronics",
  "description": "High-performance laptop",
  "thumbnail_url": "https://example.com/laptop.jpg",
  "price": 999.99,
  "discount": 10.0,
  "sku": "LAPTOP-001",
  "stock_quantity": 50,
  "is_available": true,
  "is_deleted": false,
  "created_at": "2024-03-17T10:30:00",
  "updated_at": "2024-03-17T10:30:00"
}
```

#### 2. List Products
```
GET /products?limit=10&offset=0&category=Electronics&search=laptop&min_price=100&max_price=1500
```

**Query Parameters:**
- `limit`: Number of items per page (default: 10, max: 100)
- `offset`: Number of items to skip (default: 0)
- `category`: Filter by category (optional)
- `search`: Search by product name (optional)
- `min_price`: Filter by minimum price (optional)
- `max_price`: Filter by maximum price (optional)

**Response (200 OK):**
```json
{
  "items": [
    {
      "id": 1,
      "name": "Laptop",
      "category": "Electronics",
      "price": 999.99,
      "discount": 10.0,
      "sku": "LAPTOP-001",
      "stock_quantity": 50,
      "is_available": true,
      "is_deleted": false,
      "created_at": "2024-03-17T10:30:00",
      "updated_at": "2024-03-17T10:30:00",
      "description": "High-performance laptop",
      "thumbnail_url": "https://example.com/laptop.jpg"
    }
  ],
  "total": 1,
  "limit": 10,
  "offset": 0,
  "has_more": false
}
```

#### 3. Get Product by ID
```
GET /products/{product_id}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "name": "Laptop",
  "category": "Electronics",
  "price": 999.99,
  "discount": 10.0,
  "sku": "LAPTOP-001",
  "stock_quantity": 50,
  "is_available": true,
  "is_deleted": false,
  "created_at": "2024-03-17T10:30:00",
  "updated_at": "2024-03-17T10:30:00",
  "description": "High-performance laptop",
  "thumbnail_url": "https://example.com/laptop.jpg"
}
```

#### 4. Update Product
```
PUT /products/{product_id}
Header: x-admin-token: admin-secret-token
```

**Request Body (partial update - all fields optional):**
```json
{
  "name": "High-Performance Laptop",
  "price": 1099.99,
  "stock_quantity": 45
}
```

**Response (200 OK):** Updated product object

#### 5. Delete Product (Soft Delete)
```
DELETE /products/{product_id}
Header: x-admin-token: admin-secret-token
```

**Response (200 OK):** Deleted product object with `is_deleted: true`

### Error Responses

#### 400 Bad Request
```json
{
  "detail": "Invalid request data"
}
```

#### 403 Forbidden
```json
{
  "detail": "Only admin users can perform this action"
}
```

#### 404 Not Found
```json
{
  "detail": "Product with id 999 not found"
}
```

#### 409 Conflict
```json
{
  "detail": "Product with SKU 'LAPTOP-001' already exists"
}
```

## 🧪 Testing

### Run Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app tests/

# Run specific test file
pytest tests/test_products.py

# Run specific test class
pytest tests/test_products.py::TestCreateProduct

# Run with verbose output
pytest -v
```

### Test Coverage
- ✅ Product creation (with and without auth)
- ✅ Product listing with pagination
- ✅ Filtering by category, name, price range
- ✅ Getting product by ID
- ✅ Updating products
- ✅ Soft deleting products
- ✅ Error handling (404, 403, 409, 400)
- ✅ Duplicate SKU validation
- ✅ Health check endpoint

## 🔐 Authentication

### Admin Token
All write operations (create, update, delete) require the `x-admin-token` header:

```
x-admin-token: admin-secret-token
```

⚠️ **Note**: This is a simple implementation for development. In production, use proper JWT tokens or OAuth2.

## 🗄️ Database Migrations

### Create Migration
```bash
alembic revision --autogenerate -m "Description of changes"
```

### Apply Migrations
```bash
# Upgrade to latest version
alembic upgrade head

# Upgrade to specific version
alembic upgrade 001

# Downgrade
alembic downgrade -1
```

### View Migration History
```bash
alembic history
```

## 📋 Project Structure

```
products-rest-api/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI app initialization
│   ├── config.py               # Settings management
│   ├── database.py             # Database setup
│   ├── models/
│   │   └── product.py          # SQLAlchemy models
│   ├── schemas/
│   │   └── product.py          # Pydantic models
│   ├── routes/
│   │   └── products.py         # API endpoints
│   ├── crud/
│   │   └── product.py          # Database operations
│   ├── utils/
│   │   └── exceptions.py       # Custom exceptions
│   └── security/
│       └── admin.py            # Admin verification
├── migrations/
│   ├── versions/               # Migration scripts
│   ├── env.py
│   ├── script.py.mako
│   └── alembic.ini
├── tests/
│   ├── conftest.py            # Pytest fixtures
│   └── test_products.py       # Test cases
├── requirements.txt
├── .env.example
├── .gitignore
├── pytest.ini
└── docker-compose.yml
```

## 🚀 Deployment

### Using Docker

```bash
# Build and run with Docker
docker-compose up -d

# Run migrations
docker exec -it products_api alembic upgrade head

# Start API in container
docker run -e DATABASE_URL=postgresql://user:pass@postgres:5432/products_db products-api
```

### Environment Variables

Create a `.env` file based on `.env.example`:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/products_db
DEBUG=True
API_V1_STR=/api/v1
SQLALCHEMY_ECHO=False
```

## 📝 Best Practices Implemented

- ✅ PEP 8 naming conventions
- ✅ Type hints throughout
- ✅ Proper error handling
- ✅ Pydantic validation
- ✅ Connection pooling
- ✅ Soft deletes pattern
- ✅ CRUD separation
- ✅ Comprehensive documentation
- ✅ Test coverage
- ✅ SQLAlchemy best practices
- ✅ Security headers
- ✅ CORS configuration

## 🤝 Contributing

1. Create a feature branch
2. Make your changes
3. Write/update tests
4. Run tests and verify coverage
5. Submit a pull request

## 📄 License

MIT License - feel free to use this project for commercial and personal purposes.

## 📞 Support

For issues, questions, or suggestions, please create an issue in the repository.
# Products-rest-api
