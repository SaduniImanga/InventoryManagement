from typing import Optional, List
from sqlmodel import Session, select
from . import models

# Generic CRUD helpers

def create(session: Session, obj):
    session.add(obj)
    session.commit()
    session.refresh(obj)
    return obj


def get_by_id(session: Session, model, obj_id: int):
    return session.get(model, obj_id)


def list_all(session: Session, model):
    return session.exec(select(model)).all()


def delete_by_id(session: Session, model, obj_id: int) -> bool:
    obj = session.get(model, obj_id)
    if not obj:
        return False
    session.delete(obj)
    session.commit()
    return True

# Domain-specific

def find_stock_level(session: Session, product_id: int, warehouse_id: int) -> Optional[models.StockLevel]:
    stmt = select(models.StockLevel).where(
        models.StockLevel.product_id == product_id,
        models.StockLevel.warehouse_id == warehouse_id,
    )
    return session.exec(stmt).first()


def list_stock_levels(session: Session) -> List[models.StockLevel]:
    return session.exec(select(models.StockLevel)).all()


def list_stock_transactions(session: Session) -> List[models.StockTransaction]:
    return session.exec(select(models.StockTransaction).order_by(models.StockTransaction.created_at.desc())).all()
