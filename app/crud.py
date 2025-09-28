from sqlalchemy.orm import Session
from sqlalchemy import select
from . import models
from .exceptions import NotEnoughStockException

def add_product_to_order(db: Session, order_id: int, product_id: int, quantity: int):
    product = db.scalar(select(models.Product).where(models.Product.id == product_id))
    if not product:
        raise ValueError(f"Product with id {product_id} not found")
    if product.quantity < quantity:
        raise NotEnoughStockException(f"Not enough stock for product '{product.name}'. Available: {product.quantity}, Requested: {quantity}")

    order_item = db.scalar(
        select(models.OrderItem)
        .where(models.OrderItem.order_id == order_id, models.OrderItem.product_id == product_id)
    )

    if order_item:
        order_item.quantity += quantity
    else:
        order_item = models.OrderItem(order_id=order_id, product_id=product_id, quantity=quantity)
        db.add(order_item)

    product.quantity -= quantity
    db.commit()
    db.refresh(order_item)
    return order_item