from sqlalchemy import Table
from .database  import metadata,engine

# Map existing tables automatically
Category = Table("category", metadata, autoload_with=engine)
SubCategory = Table("subcategory", metadata, autoload_with=engine)
Item=Table("item",metadata,autoload_with=engine)

