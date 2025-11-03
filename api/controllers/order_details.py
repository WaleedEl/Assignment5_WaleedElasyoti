from fastapi import Response, status
from sqlalchemy.orm import Session
from api.models import models, schemas

def create(db: Session, detail: schemas.OrderDetailCreate):
    obj = models.OrderDetail(
        order_id=detail.order_id,
        sandwich_id=detail.sandwich_id,
        quantity=detail.quantity,
        line_price=detail.line_price,
    )
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

def read_all(db: Session):
    return db.query(models.OrderDetail).all()

def read_one(db: Session, order_detail_id: int):
    return db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id).first()

def update(db: Session, order_detail_id: int, detail: schemas.OrderDetailUpdate):
    q = db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id)
    q.update(detail.dict(exclude_unset=True), synchronize_session=False)
    db.commit()
    return q.first()

def delete(db: Session, order_detail_id: int):
    q = db.query(models.OrderDetail).filter(models.OrderDetail.id == order_detail_id)
    q.delete(synchronize_session=False); db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
