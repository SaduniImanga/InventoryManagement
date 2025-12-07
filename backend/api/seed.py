from sqlmodel import Session
from .db import engine
from . import models


def run_seed():
    with Session(engine) as session:
        # Products
        if not session.query(models.Product).first():
            p1 = models.Product(sku="SKU-001", name="Example Product 1")
            p2 = models.Product(sku="SKU-002", name="Example Product 2")
            session.add_all([p1, p2])
            session.commit()
        # Warehouses
        if not session.query(models.Warehouse).first():
            w1 = models.Warehouse(code="WH-1", name="Main Warehouse")
            w2 = models.Warehouse(code="WH-2", name="Secondary Warehouse")
            session.add_all([w1, w2])
            session.commit()
        # Suppliers
        if not session.query(models.Supplier).first():
            s1 = models.Supplier(name="ACME Corp", email="acme@example.com", lead_time_days=7)
            session.add(s1)
            session.commit()

if __name__ == "__main__":
    run_seed()
