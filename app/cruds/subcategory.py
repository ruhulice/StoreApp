from sqlalchemy  import select,insert,update,delete
from sqlalchemy.orm import Session
from .. import models,schemas



def get_all_subcategory(db:Session):
  data=select(models.SubCategory)
  result=db.execute(data).all()
  return [dict(row._mapping) for row in result]


def get_subcategory(subcategory_id:int,db:Session):
  stmt=select(models.SubCategory).where(models.SubCategory.c.id==subcategory_id)
  result=db.execute(stmt).fetchone()
  return dict(result._mapping) if result else None

def create_subcategory(subcategory:schemas.SubCategory,db:Session):
  print(subcategory)
  stmt=insert(models.SubCategory).values(name=subcategory.name,categoryid=subcategory.categoryid,remarks=subcategory.remarks,iuser=subcategory.iuser,idate=subcategory.idate).returning(models.SubCategory.c.id)
  result=db.execute(stmt)
  db.commit()
  inserted_id=result.scalar_one()
  return {"id":inserted_id,"message":"Sub Category created successfully"}

def update_subcategory(subcategory_id:int,subcategory:schemas.SubCategory,db:Session):
  print(subcategory)
  stmt=update(models.SubCategory).where(models.SubCategory.c.id==subcategory_id).values(name=subcategory.name,categoryid=subcategory.categoryid ,remarks=subcategory.remarks).returning(models.SubCategory.c.id)
  result=db.execute(stmt)
  db.commit()
  updated_id=result.scalar_one_or_none()
  return {"id":updated_id,"message":"Sub Category updated successfylly"}

def delete_subcategory(subcategory_id:int,db:Session):
  stmt=delete(models.SubCategory).where(models.SubCategory.c.id==subcategory_id).returning(models.SubCategory.c.id)
  data=db.execute(stmt)
  db.commit()
  deleted_id=data.scalar_one_or_none()
  return {"id":deleted_id,"message":"Deleted successfully"}





