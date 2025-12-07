from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from ..db import get_session
from .. import models, schemas

router = APIRouter(prefix="/api/warehouses", tags=["warehouses"])


@router.get("/", response_model=list[schemas.WarehouseRead])
def list_warehouses(session: Session = Depends(get_session)):
    return session.exec(select(models.Warehouse)).all()


@router.get("/{warehouse_id}", response_model=schemas.WarehouseRead)
def get_warehouse(warehouse_id: int, session: Session = Depends(get_session)):
    obj = session.get(models.Warehouse, warehouse_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Warehouse not found")
    return obj


@router.post("/", response_model=schemas.WarehouseRead, status_code=201)
def create_warehouse(payload: schemas.WarehouseCreate, session: Session = Depends(get_session)):
    exists = session.exec(select(models.Warehouse).where(models.Warehouse.code == payload.code)).first()
    if exists:
        raise HTTPException(status_code=422, detail="Code already exists")
    obj = models.Warehouse(**payload.model_dump())
    session.add(obj)
    session.commit()
    session.refresh(obj)
    return obj


@router.put("/{warehouse_id}", response_model=schemas.WarehouseRead)
def update_warehouse(warehouse_id: int, payload: schemas.WarehouseUpdate, session: Session = Depends(get_session)):
    obj = session.get(models.Warehouse, warehouse_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Warehouse not found")
    data = payload.model_dump(exclude_unset=True)
    for k, v in data.items():
        setattr(obj, k, v)
    session.add(obj)
    session.commit()
    session.refresh(obj)
    return obj


@router.delete("/{warehouse_id}", status_code=204)
def delete_warehouse(warehouse_id: int, session: Session = Depends(get_session)):
    obj = session.get(models.Warehouse, warehouse_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Warehouse not found")
    session.delete(obj)
    session.commit()
