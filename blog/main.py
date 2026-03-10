from fastapi import FastAPI 
from . import models,database #'from .' will work if init.py and main.py are not in same folder  
from .routers import blog, user, authentication

app=FastAPI()
# models.Base.metadata.drop_all(bind=database.engine)   # Deletes old tables(Only use it for refreshing the schemas so that they match with pydantic and sqlalchemy)
models.Base.metadata.create_all(bind=database.engine)  # Creates new schema

app.include_router(blog.router)
app.include_router(user.router)
app.include_router(authentication.router)