from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, validator
from typing import Optional
from . import crud, models
from .database import engine, get_db
from .exceptions import NotEnoughStockException

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Order Service API", version="1.0.0")

class OrderItemAddRequest(BaseModel):
    order_id: int
    product_id: int
    quantity: int

    @validator('quantity')
    def quantity_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('Quantity must be greater than 0')
        return v

class OrderItemResponse(BaseModel):
    product_id: int
    quantity: int

    class Config:
        from_attributes = True

@app.post("/order-items/", response_model=OrderItemResponse, status_code=status.HTTP_201_CREATED)
def add_item_to_order(item: OrderItemAddRequest, db: Session = Depends(get_db)):
    try:
        db_item = crud.add_product_to_order(db=db, order_id=item.order_id, product_id=item.product_id, quantity=item.quantity)
        return db_item
    except NotEnoughStockException as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="An internal server error occurred")

@app.get("/")
def read_root():
    return {"message": "Order Service API is running. Go to /docs for documentation."}