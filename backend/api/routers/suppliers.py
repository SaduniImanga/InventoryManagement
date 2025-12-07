from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from ..db import get_session
from .. import models, schemas

router = APIRouter(prefix="/api/suppliers", tags=["suppliers"])


@router.get("/", response_model=list[schemas.SupplierRead])
def list_suppliers(session: Session = Depends(get_session)):
    return session.exec(select(models.Supplier)).all()


@router.get("/{supplier_id}", response_model=schemas.SupplierRead)
def get_supplier(supplier_id: int, session: Session = Depends(get_session)):
    obj = session.get(models.Supplier, supplier_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Supplier not found")
    return obj


@router.post("/", response_model=schemas.SupplierRead, status_code=201)
def create_supplier(payload: schemas.SupplierCreate, session: Session = Depends(get_session)):
    obj = models.Supplier(**payload.model_dump())
    session.add(obj)
    session.commit()
    session.refresh(obj)
    return obj


@router.put("/{supplier_id}", response_model=schemas.SupplierRead)
def update_supplier(supplier_id: int, payload: schemas.SupplierUpdate, session: Session = Depends(get_session)):
    obj = session.get(models.Supplier, supplier_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Supplier not found")
    data = payload.model_dump(exclude_unset=True)
    for k, v in data.items():
        setattr(obj, k, v)
    session.add(obj)
    session.commit()
    session.refresh(obj)
    return obj


@router.delete("/{supplier_id}", status_code=204)
def delete_supplier(supplier_id: int, session: Session = Depends(get_session)):
    obj = session.get(models.Supplier, supplier_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Supplier not found")
    session.delete(obj)
    session.commit()
