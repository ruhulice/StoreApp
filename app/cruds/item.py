from sqlalchemy import select,insert,update,delete
from sqlalchemy.orm import Session
from .. import models,schemas

def get_all_items(db:Session):
  stmt=select(models.Item)
  data=db.execute(stmt).fetchall()
  return [dict(row._mapping)  for row in data]

def get_item(item_id:int,db:Session):
  stmt=select(models.Item).where(models.Item.c.id==item_id)
  data=db.execute(stmt).fetchone()
  return dict(data._mapping) if data else None

def create_item(item:schemas.Item,db:Session):
  stmt=insert(models.Item).values(item_code=item.item_code ,name=item.name ,subcategory_id=item.subcategory_id ,uom_id=item.uom_id ,reorder_level=item.reorder_level).returning(models.Item.c.id)
  data=db.execute(stmt)
  db.commit()
  inserted_id=data.scalar_one()
  return {"id":inserted_id,"message":"Item inserted successfully"}

def update_item(item_id:int,item:schemas.Item,db:Session):
  stmt=update(models.Item).where(models.Item.c.id==item_id).values(item_code=item.item_code ,name=item.name ,subcategory_id=item.subcategory_id ,uom_id=item.uom_id).returning(models.Item.c.id)
  data=db.execute(stmt)
  db.commit()
  updated_id=data.scalar_one_or_none()
  return {"id":updated_id,"message":"Item updated successfully"}

def delete_item(item_id:int,db:Session):
  stmt=delete(models.Item).where(models.Item.c.id).returning(models.Item.c.id)
  data=db.execute(stmt)
  db.commit()
  deleted_id=data.scalar_one_or_none()
  return {"id":deleted_id,"message":"Item updated successfully"}


