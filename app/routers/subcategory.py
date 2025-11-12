from fastapi  import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database  import get_db
from .. import schemas
from app.cruds.subcategory  import get_all_subcategory,get_subcategory,create_subcategory,update_subcategory,delete_subcategory

router=APIRouter(prefix="/subcategory", tags=["SubCategory"])

@router.get("/")
def getsubcategories(db:Session=Depends(get_db)):
  return get_all_subcategory(db)

@router.get("/{subcategory_id}")
def getsubcategory(subcategory_id:int,db:Session=Depends(get_db)):
  return get_subcategory(subcategory_id,db)

@router.post("/")
def createSubcategory(subcategory: schemas.SubCategory,db:Session=Depends(get_db)):
  return create_subcategory(subcategory,db)

@router.put("/{subcategory_id}")
def updatesubcategory(subcategory_id:int,subcategory:schemas.SubCategory,db:Session=Depends(get_db)):
  return update_subcategory(subcategory_id,subcategory,db)

@router.delete("/{subcategory_id}")
def delesubcategory(subcategory_id:int,db:Session=Depends(get_db)):
  return delete_subcategory(subcategory_id,db)
