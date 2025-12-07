from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from ..db import get_session
from .. import models, schemas

router = APIRouter(prefix="/api/products", tags=["products"])


@router.get("/", response_model=list[schemas.ProductRead])
def list_products(session: Session = Depends(get_session)):
    return session.exec(select(models.Product)).all()


@router.get("/{product_id}", response_model=schemas.ProductRead)
def get_product(product_id: int, session: Session = Depends(get_session)):
    product = session.get(models.Product, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.post("/", response_model=schemas.ProductRead, status_code=201)
def create_product(payload: schemas.ProductCreate, session: Session = Depends(get_session)):
    # enforce unique sku
    exists = session.exec(select(models.Product).where(models.Product.sku == payload.sku)).first()
    if exists:
        raise HTTPException(status_code=422, detail="SKU already exists")
    obj = models.Product(**payload.model_dump())
    session.add(obj)
    session.commit()
    session.refresh(obj)
    return obj


@router.put("/{product_id}", response_model=schemas.ProductRead)
def update_product(product_id: int, payload: schemas.ProductUpdate, session: Session = Depends(get_session)):
    obj = session.get(models.Product, product_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Product not found")
    data = payload.model_dump(exclude_unset=True)
    for k, v in data.items():
        setattr(obj, k, v)
    session.add(obj)
    session.commit()
    session.refresh(obj)
    return obj


@router.delete("/{product_id}", status_code=204)
def delete_product(product_id: int, session: Session = Depends(get_session)):
    obj = session.get(models.Product, product_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Product not found")
    session.delete(obj)
    session.commit()
