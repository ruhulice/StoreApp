from sqlalchemy import select,insert,update,delete
from sqlalchemy.orm import Session
from .. import models
from .. import schemas

def get_all_categories(db: Session):
    stmt = select(models.Category)
    result = db.execute(stmt).all()
    return [dict(row._mapping) for row in result]

def get_category(category_id: int,db: Session):
    print("id"+str(category_id))
    stmt = select(models.Category).where(models.Category.c.id == category_id)
    result = db.execute(stmt).fetchone()
    return dict(result._mapping) if result else None

def create_category(category:schemas.Category,db: Session):
    stmt=insert(models.Category).values(name=category.name,categorycode=category.categorycode).returning(models.Category.c.id)
    result=db.execute(stmt)
    db.commit()
    inserted_id=result.scalar_one()
    return {"id":inserted_id,"name":category.name,"categorycode":category.categorycode}

def update_category(category_id: int, category:schemas.Category,db: Session):
    stmt=update(models.Category).where(models.Category.c.id==category_id).values(name=category.name,categorycode=category.categorycode).returning(models.Category.c.id)
    result=db.execute(stmt)
    db.commit()
    updated_id=result.scalar_one_or_none()
    return {"id":updated_id,"name":category.name,"categorycode":category.categorycode}

def delete_category(category_id: int,db: Session):
    stmt=delete(models.Category).where(models.Category.c.id==category_id).returning(models.Category.c.id)
    result=db.execute(stmt)
    deleted_id=result.scalar_one_or_none()
    db.commit()
    return {"status": "deleted","id":deleted_id}

