from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import SessionLocal
from .. import crud, schemas

router = APIRouter(prefix="/api/products", tags=["Products"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close


@router.post("/", response_model=schemas.ProductOut)
def create(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.create_products(db,product)

@router.get("/",response_model=list[schemas.ProductOut])
def read_all(db: Session = Depends(get_db)):
    return crud.get_products(db)

@router.get("/{product_id}", response_model=schemas.ProductOut)
def read(product_id: int, db: Session = Depends(get_db)):
    product = crud.get_product(db,product_id)
    if not product:
        raise HTTPException(404,"Product not Found")
    return product

@router.delete("/{product_id}")
def delete(product_id: int, db: Session= Depends(get_db)):
    if not crud.delete_product(db,product_id):
        raise  HTTPException(404,"product not found")
    return {"detail":"Deleted"}