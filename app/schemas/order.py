"""Pydantic schemas for Order"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class OrderItemBase(BaseModel):
    """Base order item schema"""
    product_id: int = Field(..., description="Product ID")
    quantity: int = Field(..., ge=1, description="Quantity")
    price: float = Field(..., gt=0, description="Price at purchase")
    discount: float = Field(0.0, ge=0, le=100, description="Discount percentage")


class OrderItemCreate(OrderItemBase):
    """Schema for creating order item"""
    pass


class OrderItemResponse(OrderItemBase):
    """Schema for order item response"""
    id: int

    class Config:
        from_attributes = True


class OrderBase(BaseModel):
    """Base order schema"""
    user_id: int = Field(..., description="User ID")
    total_price: float = Field(..., ge=0, description="Total order price")
    status: str = Field("pending", description="Order status")
    notes: Optional[str] = Field(None, description="Order notes")


class OrderCreate(BaseModel):
    """Schema for creating order"""
    user_id: int = Field(..., description="User ID")
    items: list[OrderItemCreate] = Field(..., description="Order items")


class OrderResponse(OrderBase):
    """Schema for order response"""
    id: int
    items: list[OrderItemResponse]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class OrderListResponse(BaseModel):
    """Schema for order list response"""
    items: list[OrderResponse]
    total: int
