from typing import Optional
from sqlmodel import Session
from . import models, repos


def ensure_stock_level(session: Session, product_id: int, warehouse_id: int) -> models.StockLevel:
    sl = repos.find_stock_level(session, product_id, warehouse_id)
    if sl:
        return sl
    sl = models.StockLevel(product_id=product_id, warehouse_id=warehouse_id, on_hand=0.0, reserved=0.0)
    session.add(sl)
    session.commit()
    session.refresh(sl)
    return sl


def record_tx(session: Session, product_id: int, warehouse_id: int, qty: float, type_: str, ref_type: Optional[str], ref_id: Optional[str]) -> models.StockTransaction:
    tx = models.StockTransaction(
        product_id=product_id,
        warehouse_id=warehouse_id,
        qty=qty,
        type=type_,
        ref_type=ref_type,
        ref_id=ref_id,
    )
    session.add(tx)
    session.commit()
    session.refresh(tx)
    return tx


def receive(session: Session, product_id: int, warehouse_id: int, qty: float, ref_type: Optional[str], ref_id: Optional[str]):
    if qty <= 0:
        raise ValueError("qty must be positive")
    ensure_stock_level(session, product_id, warehouse_id)
    sl = repos.find_stock_level(session, product_id, warehouse_id)
    sl.on_hand += qty
    session.add(sl)
    session.commit()
    return record_tx(session, product_id, warehouse_id, qty, models.StockTxType.RECEIPT, ref_type, ref_id)


def issue(session: Session, product_id: int, warehouse_id: int, qty: float, ref_type: Optional[str], ref_id: Optional[str]):
    if qty <= 0:
        raise ValueError("qty must be positive")
    sl = ensure_stock_level(session, product_id, warehouse_id)
    if sl.on_hand < qty:
        raise ValueError("insufficient stock")
    sl.on_hand -= qty
    session.add(sl)
    session.commit()
    return record_tx(session, product_id, warehouse_id, -qty, models.StockTxType.ISSUE, ref_type, ref_id)


def transfer(session: Session, product_id: int, from_wh: int, to_wh: int, qty: float, ref_type: Optional[str], ref_id: Optional[str]):
    if from_wh == to_wh:
        raise ValueError("from and to warehouse must differ")
    if qty <= 0:
        raise ValueError("qty must be positive")
    # issue from source
    issue(session, product_id, from_wh, qty, ref_type, ref_id)
    # receive at destination
    receive(session, product_id, to_wh, qty, ref_type, ref_id)
    # additional explicit transfer tx records (optional): already captured as ISSUE(-qty) and RECEIPT(+qty)
    return True
