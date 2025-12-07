from __future__ import annotations
from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship


class ProductBase(SQLModel):
    sku: str = Field(index=True, max_length=64)
    name: str
    unit: str = "pcs"
    active: bool = True


class Product(ProductBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class WarehouseBase(SQLModel):
    code: str = Field(index=True, max_length=32)
    name: str
    location: Optional[str] = None


class Warehouse(WarehouseBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


class SupplierBase(SQLModel):
    name: str
    email: Optional[str] = None
    lead_time_days: Optional[int] = None


class Supplier(SupplierBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


class StockLevelBase(SQLModel):
    product_id: int = Field(foreign_key="product.id")
    warehouse_id: int = Field(foreign_key="warehouse.id")
    on_hand: float = 0
    reserved: float = 0
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class StockLevel(StockLevelBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


class StockTxType:
    RECEIPT = "RECEIPT"
    ISSUE = "ISSUE"
    TRANSFER_IN = "TRANSFER_IN"
    TRANSFER_OUT = "TRANSFER_OUT"
    ADJUSTMENT = "ADJUSTMENT"


class StockTransactionBase(SQLModel):
    product_id: int = Field(foreign_key="product.id")
    warehouse_id: int = Field(foreign_key="warehouse.id")
    qty: float
    type: str
    ref_type: Optional[str] = None
    ref_id: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


class StockTransaction(StockTransactionBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
