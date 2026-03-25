"""Pytest configuration and fixtures"""
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from app.main import app
from app.database import Base, get_db
from app.models.product import Product


# Create in-memory SQLite database for testing
SQLALCHEMY_TEST_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_TEST_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db():
    """Create a new database session for each test"""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    yield db
    db.close()
    Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db):
    """Create a test client with overridden database dependency"""
    def override_get_db():
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture(scope="function")
def admin_headers():
    """Return admin headers for authenticated requests"""
    return {"x-admin-token": "admin-secret-token"}


@pytest.fixture(scope="function")
def sample_product(db):
    """Create a sample product for testing"""
    product = Product(
        name="Test Product",
        category="Electronics",
        description="A test product",
        thumbnail_url="https://example.com/image.jpg",
        price=99.99,
        discount=10.0,
        sku="TEST-001",
        stock_quantity=50,
        is_available=True,
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product
