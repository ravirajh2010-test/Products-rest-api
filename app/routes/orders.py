"""API routes for Orders"""
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.order import OrderCreate, OrderResponse, OrderListResponse
from app.crud.order import OrderCRUD

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("", response_model=OrderResponse, status_code=201)
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
):
    """Create a new order"""
    return OrderCRUD.create_order(db, order)


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
):
    """Get order by ID"""
    order = OrderCRUD.get_order_by_id(db, order_id)
    if not order:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail=f"Order {order_id} not found")
    return order


@router.get("", response_model=OrderListResponse)
def list_user_orders(
    user_id: int,
    limit: int = 10,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    """List orders for a user"""
    orders, total = OrderCRUD.list_user_orders(db, user_id, limit, offset)
    return OrderListResponse(
        items=orders,
        total=total,
    )


@router.put("/{order_id}/status")
def update_order_status(
    order_id: int,
    status: str,
    db: Session = Depends(get_db),
):
    """Update order status"""
    order = OrderCRUD.update_order_status(db, order_id, status)
    if not order:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail=f"Order {order_id} not found")
    return order


@router.delete("/{order_id}", status_code=204)
def delete_order(
    order_id: int,
    db: Session = Depends(get_db),
):
    """Delete an order"""
    if not OrderCRUD.delete_order(db, order_id):
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail=f"Order {order_id} not found")
    return None
