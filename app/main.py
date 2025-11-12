from fastapi import FastAPI
from app.routers  import category,subcategory,item
# from app.database import Base,engine

app = FastAPI(title="Store Management API")

# app.include_router(category.router)
# app.include_router(subcategory.router)
app.include_router(item.router)


# @app.get("/")
# def root():
#     return {"message": "Welcome to Store Management API"}