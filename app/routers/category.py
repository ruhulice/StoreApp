from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.cruds.category import get_all_categories, get_category, create_category,update_category,delete_category
from .. import schemas

router = APIRouter(prefix="/category" , tags=["Category"])

@router.get("/")
def getCategories(db: Session = Depends(get_db)):
    return get_all_categories(db)

@router.get("/{category_id}")
def getCategory(category_id: int, db: Session = Depends(get_db)):
    return get_category(category_id,db)

@router.post("/")
def createCategory(category:schemas.Category, db: Session = Depends(get_db)):
    return create_category(category,db)

@router.put("/{category_id}")
def updateCategory(category_id: int, category: schemas.Category, db: Session = Depends(get_db)):
    return update_category(category_id, category,db)

@router.delete("/{category_id}")
def deleteCategory(category_id: int, db: Session = Depends(get_db)):
    return delete_category(category_id,db)
