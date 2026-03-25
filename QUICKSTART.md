# Quick Start Guide

## ⚡ Get Started in 5 Minutes

### Step 1: Setup Environment
```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate  # Windows
# OR
source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Start PostgreSQL
```bash
# Make sure Docker is running, then:
docker-compose up -d

# Verify PostgreSQL is ready (wait 10 seconds)
```

### Step 3: Setup Database
```bash
# Create .env file from example
copy .env.example .env  # Windows
# OR
cp .env.example .env  # macOS/Linux

# Run migrations to create tables
alembic upgrade head
```

### Step 4: Start the API
```bash
# Start the development server
python main.py

# OR
python -m uvicorn app.main:app --reload
```

You should see:
```
Uvicorn running on http://0.0.0.0:8000
```

### Step 5: Test the API

#### Option A: Using Swagger UI (Recommended)
Open in browser: http://localhost:8000/api/docs

#### Option B: Using cURL

**Create a Product (Admin)**
```bash
curl -X POST http://localhost:8000/api/v1/products \
  -H "Content-Type: application/json" \
  -H "x-admin-token: admin-secret-token" \
  -d '{
    "name": "iPhone 15",
    "category": "Electronics",
    "price": 999.99,
    "discount": 5.0,
    "sku": "IPHONE-15-001",
    "stock_quantity": 100,
    "description": "Latest iPhone model",
    "thumbnail_url": "https://example.com/iphone15.jpg"
  }'
```

**List Products**
```bash
curl http://localhost:8000/api/v1/products
```

**Get Product by ID**
```bash
curl http://localhost:8000/api/v1/products/1
```

**Update Product (Admin)**
```bash
curl -X PUT http://localhost:8000/api/v1/products/1 \
  -H "Content-Type: application/json" \
  -H "x-admin-token: admin-secret-token" \
  -d '{
    "price": 949.99,
    "stock_quantity": 95
  }'
```

**Delete Product (Admin)**
```bash
curl -X DELETE http://localhost:8000/api/v1/products/1 \
  -H "x-admin-token: admin-secret-token"
```

### Step 6: Run Tests
```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test
pytest tests/test_products.py::TestCreateProduct::test_create_product_success
```

## 🔑 Important Notes

### Admin Token
All write operations need the admin header:
```
x-admin-token: admin-secret-token
```

### Database URLs
The app uses this by default:
```
postgresql://username:password@localhost:5432/products_db
```

Update `.env` if your PostgreSQL credentials are different.

### Stop Services
```bash
# Stop PostgreSQL
docker-compose down

# Deactivate Python environment
deactivate
```

## 📚 API Examples

### Filter by Category
```
GET /api/v1/products?category=Electronics
```

### Search by Name
```
GET /api/v1/products?search=laptop
```

### Filter by Price Range
```
GET /api/v1/products?min_price=100&max_price=500
```

### Pagination
```
GET /api/v1/products?limit=20&offset=40
```

### Combined Filters
```
GET /api/v1/products?category=Electronics&search=phone&min_price=500&max_price=1500&limit=10&offset=0
```

## ✅ Troubleshooting

### Port 8000 Already in Use
```bash
# Change port
python -m uvicorn app.main:app --reload --port 8001
```

### PostgreSQL Connection Error
```bash
# Check if container is running
docker ps

# Check logs
docker-compose logs postgres

# Restart
docker-compose restart postgres
```

### Module Not Found
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### Migration Issues
```bash
# Check current version
alembic current

# View history
alembic history

# Downgrade and try again
alembic downgrade base
alembic upgrade head
```

## 📖 Additional Resources

- Full Documentation: See [README.md](README.md)
- Swagger Docs: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc
- FastAPI: https://fastapi.tiangolo.com/
- SQLAlchemy: https://www.sqlalchemy.org/
- Alembic: https://alembic.sqlalchemy.org/

## 🎉 You're Ready!

You now have a fully functional RESTful API for managing products. Happy coding!
