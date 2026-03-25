"""Pydantic schemas for Product"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class ProductBase(BaseModel):
    """Base product schema with common fields"""
    name: str = Field(..., min_length=1, max_length=255, description="Product name")
    category: str = Field(..., min_length=1, max_length=100, description="Product category")
    description: Optional[str] = Field(None, description="Product description")
    thumbnail_url: Optional[str] = Field(None, max_length=500, description="Product thumbnail URL")
    price: float = Field(..., gt=0, description="Product price")
    discount: float = Field(0.0, ge=0, le=100, description="Discount percentage (0-100)")
    sku: str = Field(..., min_length=1, max_length=100, description="Product SKU")
    stock_quantity: int = Field(default=0, ge=0, description="Stock quantity")
    is_available: bool = Field(default=True, description="Is product available")


class ProductCreate(ProductBase):
    """Schema for creating a new product"""
    pass


class ProductUpdate(BaseModel):
    """Schema for updating a product"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    category: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None
    thumbnail_url: Optional[str] = Field(None, max_length=500)
    price: Optional[float] = Field(None, gt=0)
    discount: Optional[float] = Field(None, ge=0, le=100)
    sku: Optional[str] = Field(None, min_length=1, max_length=100)
    stock_quantity: Optional[int] = Field(None, ge=0)
    is_available: Optional[bool] = None


class ProductResponse(ProductBase):
    """Schema for product response"""
    id: int
    is_deleted: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class PaginationParams(BaseModel):
    """Query parameters for pagination and filtering"""
    limit: int = Field(10, ge=1, le=100, description="Number of items per page")
    offset: int = Field(0, ge=0, description="Number of items to skip")
    category: Optional[str] = Field(None, description="Filter by category")
    search: Optional[str] = Field(None, description="Search by product name")
    min_price: Optional[float] = Field(None, ge=0, description="Filter by minimum price")
    max_price: Optional[float] = Field(None, ge=0, description="Filter by maximum price")


class PaginatedProductResponse(BaseModel):
    """Paginated response"""
    items: list[ProductResponse]
    total: int
    limit: int
    offset: int
    has_more: bool
