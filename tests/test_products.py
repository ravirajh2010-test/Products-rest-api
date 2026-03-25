"""Tests for Product endpoints"""
import pytest
from fastapi import status


class TestCreateProduct:
    """Test product creation"""

    def test_create_product_success(self, client, admin_headers):
        """Test successful product creation"""
        new_product = {
            "name": "New Product",
            "category": "Books",
            "description": "A great book",
            "thumbnail_url": "https://example.com/book.jpg",
            "price": 29.99,
            "discount": 5.0,
            "sku": "BOOK-001",
            "stock_quantity": 100,
            "is_available": True,
        }

        response = client.post(
            "/api/v1/products",
            json=new_product,
            headers=admin_headers,
        )

        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["name"] == "New Product"
        assert data["sku"] == "BOOK-001"
        assert data["price"] == 29.99
        assert data["discount"] == 5.0
        assert data["is_deleted"] is False

    def test_create_product_without_admin_token(self, client):
        """Test product creation without admin token"""
        new_product = {
            "name": "New Product",
            "category": "Books",
            "price": 29.99,
            "sku": "BOOK-002",
        }

        response = client.post("/api/v1/products", json=new_product)

        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_create_product_duplicate_sku(self, client, admin_headers, sample_product):
        """Test product creation with duplicate SKU"""
        new_product = {
            "name": "Another Product",
            "category": "Electronics",
            "price": 199.99,
            "sku": sample_product.sku,  # Same SKU
        }

        response = client.post(
            "/api/v1/products",
            json=new_product,
            headers=admin_headers,
        )

        assert response.status_code == status.HTTP_409_CONFLICT


class TestListProducts:
    """Test product listing"""

    def test_list_products_empty(self, client):
        """Test listing products when database is empty"""
        response = client.get("/api/v1/products")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["items"] == []
        assert data["total"] == 0
        assert data["limit"] == 10
        assert data["offset"] == 0
        assert data["has_more"] is False

    def test_list_products_with_pagination(self, client, admin_headers, db):
        """Test listing products with pagination"""
        from app.models.product import Product

        # Create 5 products
        for i in range(5):
            product = Product(
                name=f"Product {i}",
                category="Electronics",
                price=100.0 + i,
                sku=f"SKU-{i}",
            )
            db.add(product)
        db.commit()

        response = client.get(
            "/api/v1/products?limit=2&offset=0",
            headers=admin_headers,
        )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data["items"]) == 2
        assert data["total"] == 5
        assert data["has_more"] is True

    def test_list_products_filter_by_category(self, client, admin_headers, db):
        """Test filtering products by category"""
        from app.models.product import Product

        # Create products with different categories
        for category in ["Electronics", "Books", "Clothing"]:
            product = Product(
                name=f"Product in {category}",
                category=category,
                price=50.0,
                sku=f"SKU-{category}",
            )
            db.add(product)
        db.commit()

        response = client.get(
            "/api/v1/products?category=Books",
            headers=admin_headers,
        )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data["items"]) == 1
        assert data["items"][0]["category"] == "Books"

    def test_list_products_search_by_name(self, client, admin_headers, db):
        """Test searching products by name"""
        from app.models.product import Product

        products = [
            Product(name="Laptop Computer", category="Electronics", price=999.99, sku="LAPTOP-001"),
            Product(name="Desktop Computer", category="Electronics", price=1299.99, sku="DESKTOP-001"),
            Product(name="Python Book", category="Books", price=49.99, sku="BOOK-001"),
        ]
        for p in products:
            db.add(p)
        db.commit()

        response = client.get(
            "/api/v1/products?search=Computer",
            headers=admin_headers,
        )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data["items"]) == 2
        assert all("Computer" in item["name"] for item in data["items"])

    def test_list_products_filter_by_price(self, client, admin_headers, db):
        """Test filtering products by price range"""
        from app.models.product import Product

        products = [
            Product(name="Cheap Item", category="Test", price=10.0, sku="CHEAP"),
            Product(name="Medium Item", category="Test", price=50.0, sku="MEDIUM"),
            Product(name="Expensive Item", category="Test", price=500.0, sku="EXPENSIVE"),
        ]
        for p in products:
            db.add(p)
        db.commit()

        response = client.get(
            "/api/v1/products?min_price=30&max_price=100",
            headers=admin_headers,
        )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data["items"]) == 1
        assert data["items"][0]["name"] == "Medium Item"

    def test_list_products_exclude_soft_deleted(self, client, admin_headers, db):
        """Test that soft-deleted products are excluded"""
        from app.models.product import Product

        # Create a product and soft-delete it
        product = Product(
            name="Deleted Product",
            category="Test",
            price=50.0,
            sku="DELETED",
            is_deleted=True,
        )
        db.add(product)
        db.commit()

        response = client.get(
            "/api/v1/products",
            headers=admin_headers,
        )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert len(data["items"]) == 0


class TestGetProduct:
    """Test getting a single product"""

    def test_get_product_success(self, client, sample_product):
        """Test successful product retrieval"""
        response = client.get(f"/api/v1/products/{sample_product.id}")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["id"] == sample_product.id
        assert data["name"] == "Test Product"
        assert data["sku"] == "TEST-001"

    def test_get_product_not_found(self, client):
        """Test getting non-existent product"""
        response = client.get("/api/v1/products/9999")

        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_get_deleted_product_not_found(self, client, db):
        """Test that soft-deleted products return 404"""
        from app.models.product import Product

        product = Product(
            name="Deleted",
            category="Test",
            price=50.0,
            sku="DEL",
            is_deleted=True,
        )
        db.add(product)
        db.commit()

        response = client.get(f"/api/v1/products/{product.id}")

        assert response.status_code == status.HTTP_404_NOT_FOUND


class TestUpdateProduct:
    """Test product updates"""

    def test_update_product_success(self, client, admin_headers, sample_product):
        """Test successful product update"""
        update_data = {
            "name": "Updated Product",
            "price": 199.99,
        }

        response = client.put(
            f"/api/v1/products/{sample_product.id}",
            json=update_data,
            headers=admin_headers,
        )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["name"] == "Updated Product"
        assert data["price"] == 199.99
        assert data["sku"] == "TEST-001"  # SKU unchanged

    def test_update_product_without_admin(self, client, sample_product):
        """Test product update without admin token"""
        update_data = {"name": "Updated"}

        response = client.put(
            f"/api/v1/products/{sample_product.id}",
            json=update_data,
        )

        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_update_product_not_found(self, client, admin_headers):
        """Test updating non-existent product"""
        update_data = {"name": "Updated"}

        response = client.put(
            "/api/v1/products/9999",
            json=update_data,
            headers=admin_headers,
        )

        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_update_product_duplicate_sku(self, client, admin_headers, db):
        """Test updating to a duplicate SKU"""
        from app.models.product import Product

        product1 = Product(
            name="Product 1",
            category="Test",
            price=100.0,
            sku="SKU-1",
        )
        product2 = Product(
            name="Product 2",
            category="Test",
            price=200.0,
            sku="SKU-2",
        )
        db.add(product1)
        db.add(product2)
        db.commit()

        update_data = {"sku": "SKU-2"}

        response = client.put(
            f"/api/v1/products/{product1.id}",
            json=update_data,
            headers=admin_headers,
        )

        assert response.status_code == status.HTTP_409_CONFLICT


class TestDeleteProduct:
    """Test product deletion"""

    def test_delete_product_success(self, client, admin_headers, sample_product):
        """Test successful product soft-delete"""
        response = client.delete(
            f"/api/v1/products/{sample_product.id}",
            headers=admin_headers,
        )

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["is_deleted"] is True

        # Verify product is not listed
        list_response = client.get("/api/v1/products")
        assert len(list_response.json()["items"]) == 0

    def test_delete_product_without_admin(self, client, sample_product):
        """Test product deletion without admin token"""
        response = client.delete(f"/api/v1/products/{sample_product.id}")

        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_delete_product_not_found(self, client, admin_headers):
        """Test deleting non-existent product"""
        response = client.delete(
            "/api/v1/products/9999",
            headers=admin_headers,
        )

        assert response.status_code == status.HTTP_404_NOT_FOUND


class TestHealthCheck:
    """Test health check endpoint"""

    def test_health_check(self, client):
        """Test health check endpoint"""
        response = client.get("/health")

        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["status"] == "healthy"
