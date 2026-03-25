"""CRUD operations for Order"""
from sqlalchemy.orm import Session
from sqlalchemy import and_

from app.models.order import Order, OrderItem
from app.schemas.order import OrderCreate, OrderResponse


class OrderCRUD:
    """CRUD operations for Order model"""

    @staticmethod
    def create_order(db: Session, order_in: OrderCreate) -> Order:
        """Create a new order with items"""
        # Create order
        db_order = Order(
            user_id=order_in.user_id,
            total_price=order_in.total_price,
        )
        db.add(db_order)
        db.flush()  # Get the ID

        # Create order items
        for item in order_in.items:
            db_item = OrderItem(
                order_id=db_order.id,
                product_id=item.product_id,
                quantity=item.quantity,
                price=item.price,
                discount=item.discount,
            )
            db.add(db_item)

        db.commit()
        db.refresh(db_order)
        return db_order

    @staticmethod
    def get_order_by_id(db: Session, order_id: int) -> Order | None:
        """Get order by ID"""
        return db.query(Order).filter(Order.id == order_id).first()

    @staticmethod
    def list_user_orders(db: Session, user_id: int, limit: int = 10, offset: int = 0) -> tuple[list[Order], int]:
        """List orders for a user"""
        query = db.query(Order).filter(Order.user_id == user_id)
        total = query.count()
        orders = query.offset(offset).limit(limit).all()
        return orders, total

    @staticmethod
    def update_order_status(db: Session, order_id: int, status: str) -> Order | None:
        """Update order status"""
        order = db.query(Order).filter(Order.id == order_id).first()
        if order:
            order.status = status
            db.add(order)
            db.commit()
            db.refresh(order)
        return order

    @staticmethod
    def delete_order(db: Session, order_id: int) -> bool:
        """Delete an order"""
        order = db.query(Order).filter(Order.id == order_id).first()
        if order:
            db.delete(order)
            db.commit()
            return True
        return False
