from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from ..db import get_session
from .. import schemas, repos, services

router = APIRouter(prefix="/api", tags=["stock"])


@router.get("/stock-levels", response_model=list[schemas.StockLevelRead])
def list_stock_levels(session: Session = Depends(get_session)):
    return repos.list_stock_levels(session)


@router.post("/stock/receive", response_model=schemas.StockTransactionRead, status_code=201)
def receive_stock(payload: schemas.StockReceiveRequest, session: Session = Depends(get_session)):
    try:
        tx = services.receive(
            session,
            product_id=payload.product_id,
            warehouse_id=payload.warehouse_id,
            qty=payload.qty,
            ref_type=payload.ref_type,
            ref_id=payload.ref_id,
        )
        return tx
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/stock/issue", response_model=schemas.StockTransactionRead, status_code=201)
def issue_stock(payload: schemas.StockIssueRequest, session: Session = Depends(get_session)):
    try:
        tx = services.issue(
            session,
            product_id=payload.product_id,
            warehouse_id=payload.warehouse_id,
            qty=payload.qty,
            ref_type=payload.ref_type,
            ref_id=payload.ref_id,
        )
        return tx
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/stock/transfer", status_code=204)
def transfer_stock(payload: schemas.StockTransferRequest, session: Session = Depends(get_session)):
    try:
        services.transfer(
            session,
            product_id=payload.product_id,
            from_wh=payload.from_warehouse_id,
            to_wh=payload.to_warehouse_id,
            qty=payload.qty,
            ref_type=payload.ref_type,
            ref_id=payload.ref_id,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/stock/transactions", response_model=list[schemas.StockTransactionRead])
def list_transactions(session: Session = Depends(get_session)):
    return repos.list_stock_transactions(session)
