from pydantic import BaseModel, Field
from typing import Optional, List

# Product
class ProductCreate(BaseModel):
    sku: str = Field(max_length=64)
    name: str
    unit: str = "pcs"
    active: bool = True

class ProductUpdate(BaseModel):
    sku: Optional[str] = None
    name: Optional[str] = None
    unit: Optional[str] = None
    active: Optional[bool] = None

class ProductRead(BaseModel):
    id: int
    sku: str
    name: str
    unit: str
    active: bool

    class Config:
        from_attributes = True

# Warehouse
class WarehouseCreate(BaseModel):
    code: str
    name: str
    location: Optional[str] = None

class WarehouseUpdate(BaseModel):
    code: Optional[str] = None
    name: Optional[str] = None
    location: Optional[str] = None

class WarehouseRead(BaseModel):
    id: int
    code: str
    name: str
    location: Optional[str] = None

    class Config:
        from_attributes = True

# Supplier
class SupplierCreate(BaseModel):
    name: str
    email: Optional[str] = None
    lead_time_days: Optional[int] = None

class SupplierUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    lead_time_days: Optional[int] = None

class SupplierRead(BaseModel):
    id: int
    name: str
    email: Optional[str] = None
    lead_time_days: Optional[int] = None

    class Config:
        from_attributes = True

# Stock
class StockLevelRead(BaseModel):
    id: int
    product_id: int
    warehouse_id: int
    on_hand: float
    reserved: float

    class Config:
        from_attributes = True

class StockReceiveRequest(BaseModel):
    product_id: int
    warehouse_id: int
    qty: float
    ref_type: Optional[str] = None
    ref_id: Optional[str] = None

class StockIssueRequest(BaseModel):
    product_id: int
    warehouse_id: int
    qty: float
    ref_type: Optional[str] = None
    ref_id: Optional[str] = None

class StockTransferRequest(BaseModel):
    product_id: int
    from_warehouse_id: int
    to_warehouse_id: int
    qty: float
    ref_type: Optional[str] = None
    ref_id: Optional[str] = None

class StockTransactionRead(BaseModel):
    id: int
    product_id: int
    warehouse_id: int
    qty: float
    type: str
    ref_type: Optional[str] = None
    ref_id: Optional[str] = None

    class Config:
        from_attributes = True
