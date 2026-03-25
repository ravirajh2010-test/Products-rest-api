"""API routes for Products"""
from typing import Annotated
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.security.admin import verify_admin_user
from app.schemas.product import (
    ProductCreate,
    ProductUpdate,
    ProductResponse,
    PaginatedProductResponse,
    PaginationParams,
)
from app.crud.product import ProductCRUD

router = APIRouter(prefix="/products", tags=["products"])


@router.post("", response_model=ProductResponse, status_code=201)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db),
    is_admin: bool = Depends(verify_admin_user),
):
    """
    Create a new product.
    
    Only admin users can create products.
    Requires 'x-admin-token' header set to 'admin-secret-token'.
    """
    return ProductCRUD.create(db, product)


@router.get("", response_model=PaginatedProductResponse)
def list_products(
    limit: Annotated[int, Query(ge=1, le=100)] = 10,
    offset: Annotated[int, Query(ge=0)] = 0,
    category: Annotated[str | None, Query()] = None,
    search: Annotated[str | None, Query()] = None,
    min_price: Annotated[float | None, Query(ge=0)] = None,
    max_price: Annotated[float | None, Query(ge=0)] = None,
    db: Session = Depends(get_db),
):
    """
    List all products with pagination and filtering.
    
    Soft-deleted products are excluded by default.
    
    Query Parameters:
    - limit: Number of items per page (default: 10)
    - offset: Number of items to skip (default: 0)
    - category: Filter by category (optional)
    - search: Search by product name (optional)
    - min_price: Filter by minimum price (optional)
    - max_price: Filter by maximum price (optional)
    """
    products, total = ProductCRUD.list_products(
        db,
        limit=limit,
        offset=offset,
        category=category,
        search=search,
        min_price=min_price,
        max_price=max_price,
    )

    has_more = (offset + limit) < total

    return PaginatedProductResponse(
        items=products,
        total=total,
        limit=limit,
        offset=offset,
        has_more=has_more,
    )


@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    """Get a product by ID"""
    return ProductCRUD.get_by_id(db, product_id)


@router.put("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product_update: ProductUpdate,
    db: Session = Depends(get_db),
    is_admin: bool = Depends(verify_admin_user),
):
    """
    Update a product.
    
    Only admin users can update products.
    Requires 'x-admin-token' header set to 'admin-secret-token'.
    """
    return ProductCRUD.update(db, product_id, product_update)


@router.delete("/{product_id}", response_model=ProductResponse)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    is_admin: bool = Depends(verify_admin_user),
):
    """
    Soft delete a product.
    
    Only admin users can delete products.
    Requires 'x-admin-token' header set to 'admin-secret-token'.
    """
    return ProductCRUD.delete(db, product_id)
