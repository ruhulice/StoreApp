from pydantic import BaseModel,Field
from datetime  import date

class Category(BaseModel):
  id:int
  name:str
  categorycode:str

  class Config:
    orm_mode=True


class SubCategory(BaseModel):
  id:int
  name:str
  categoryid:int
  remarks:str|None=None
  iuser:str |None=None
  idate:date =Field(default_factory=date.today)

  class Config:
    orm_mode=True

class Item(BaseModel):
  id:int
  item_code:str 
  name:str
  subcategory_id:int
  uom_id:int
  reorder_level:int
  is_active:bool=Field(default=True)

  class Config:
    orm_mode=True


class Division(BaseModel):
  id:int
  divisionname:str
  divisionid:int

  class Config:
    orm_mode=True

  





