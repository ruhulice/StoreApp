from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from .. import schemas
from app.cruds.item  import get_all_items,get_item,create_item,update_item,delete_item


router=APIRouter(prefix="/item", tags=["Item"])

@router.get("/")
def getItems(db:Session=Depends(get_db)):
  return get_all_items(db)

@router.get("/{item_id}")
def getItem(item_id:int,db:Session=Depends(get_db)):
  return get_item(item_id,db)

@router.post("/")
def createItem(item:schemas.Item,db:Session=Depends(get_db)):
  return create_item(item,db)

@router.put("/{item_id}")
def updateItem(item_id:int,item:schemas.Item,db:Session=Depends(get_db)):
  return update_item(item_id,item,db)

@router.delete("/{item_id}")
def deleteItem(item_id:int,db:Session=Depends(get_db)):
  return delete_item(item_id,db)