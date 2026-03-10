from pydantic import BaseModel
from typing import List

class Blog(BaseModel):
    title: str
    body: str

class showUser(BaseModel):
    name: str
    email: str
    blogs: List[Blog]
    class Config():
        from_attributes = True  

class showBlog(BaseModel):
    title: str
    body: str
    creator: showUser
    class Config:
        from_attributes = True  # Pydantic v2 equivalent of orm_mode=True

class User(BaseModel):
    name: str
    email: str
    password: str

class Login(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    email: str | None = None # optional