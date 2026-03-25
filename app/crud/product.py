"""CRUD operations for Product"""
from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import and_

from app.models.product import Product
from app.schemas.product import ProductCreate, ProductUpdate
from app.utils.exceptions import ProductNotFound, ProductAlreadyExists


class ProductCRUD:
    """CRUD operations for Product model"""

    @staticmethod
    def create(db: Session, product_in: ProductCreate) -> Product:
        """Create a new product"""
        # Check if SKU already exists
        existing = db.query(Product).filter(Product.sku == product_in.sku).first()
        if existing:
            raise ProductAlreadyExists(product_in.sku)

        db_product = Product(**product_in.model_dump())
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product

    @staticmethod
    def get_by_id(db: Session, product_id: int) -> Product:
        """Get product by ID (excluding soft deleted)"""
        product = db.query(Product).filter(
            and_(Product.id == product_id, Product.is_deleted == False)
        ).first()
        if not product:
            raise ProductNotFound(product_id)
        return product

    @staticmethod
    def list_products(
        db: Session,
        limit: int = 10,
        offset: int = 0,
        category: Optional[str] = None,
        search: Optional[str] = None,
        min_price: Optional[float] = None,
        max_price: Optional[float] = None,
    ) -> tuple[list[Product], int]:
        """
        List products with filters and pagination.
        Excludes soft-deleted products by default.
        """
        query = db.query(Product).filter(Product.is_deleted == False)

        # Apply filters
        if category:
            query = query.filter(Product.category == category)

        if search:
            query = query.filter(Product.name.ilike(f"%{search}%"))

        if min_price is not None:
            query = query.filter(Product.price >= min_price)

        if max_price is not None:
            query = query.filter(Product.price <= max_price)

        # Get total count before pagination
        total = query.count()

        # Apply pagination
        products = query.offset(offset).limit(limit).all()

        return products, total

    @staticmethod
    def update(db: Session, product_id: int, product_in: ProductUpdate) -> Product:
        """Update a product"""
        product = ProductCRUD.get_by_id(db, product_id)

        # Check if new SKU already exists (and it's different from current)
        if product_in.sku and product_in.sku != product.sku:
            existing = db.query(Product).filter(Product.sku == product_in.sku).first()
            if existing:
                raise ProductAlreadyExists(product_in.sku)

        # Update only provided fields
        update_data = product_in.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(product, field, value)

        db.add(product)
        db.commit()
        db.refresh(product)
        return product

    @staticmethod
    def delete(db: Session, product_id: int) -> Product:
        """Soft delete a product"""
        product = ProductCRUD.get_by_id(db, product_id)
        product.is_deleted = True
        db.add(product)
        db.commit()
        db.refresh(product)
        return product
