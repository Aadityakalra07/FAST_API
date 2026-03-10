from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from .. import models,schemas

def get_all(db: Session):
    blogs=db.query(models.Blog).all()
    return blogs

def create(request:schemas.Blog,db: Session):
    new_blog=models.Blog(title=request.title, body=request.body, user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def destroy(db: Session, id:int):
    blog = db.query(models.Blog).filter(models.Blog.id == id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Blog with id {id} doesn't exist")
    blog.delete(synchronize_session=False)
    db.commit()
    return {"message": "Completed the deletion"}

def update(id: int,db:Session, request:schemas.Blog):
    blog = db.query(models.Blog).filter(models.Blog.id == id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"Blog with id {id} doesn't exist")
    blog.update(request.model_dump())
    db.commit()
    return {"message": "Updated"}

def show(id:int,db:Session):
    blog=db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        # response.status_code=status.HTTP_404_NOT_FOUND
        # return {'detail':f"Blog with the id {id} doesnt exist"}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} dosent exist")
    return blog