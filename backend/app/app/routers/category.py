from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db import SessionLocal
from .. import crud, schemas

router = APIRouter(prefix="/api/categories", tags=["Categories"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close


@router.post("/",response_model=schemas.CategoryOut)
def create(category:schemas.CategoryCreate, db: Session = Depends(get_db)):
    return crud.create_category(db,category)

@router.get("/", response_model=list[schemas.CategoryOut])
def read_all(db: Session = Depends(get_db)):
    return crud.get_categories(db)

@router.get("/{category_id}", response_model=schemas.CategoryOut)
def read(category_id: int, db: Session = Depends(get_db)):
    category =crud.get_category(db,category_id)
    if not category:
        raise HTTPException(404,"Category not found")
    return category

@router.delete("/{category_id}")
def delete(category_id: int, db: Session = Depends(get_db)):
    if not crud.delete_category(db,category_id):
        raise HTTPException(404,"category not found")
    return{"detail":"Deleted"}