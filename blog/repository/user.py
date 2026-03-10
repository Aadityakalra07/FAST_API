from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from .. import models,schemas
from .. import hashing
from ..routers import user

def create(request: schemas.User, db:Session):
    hashedPassword = user.pwd_context.hash(request.password)
    new_user = models.User(
        name=request.name,
        email=request.email,
        password=hashing.Hash.bcrypt(request.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)  
    return new_user

def show(id: int, db:Session):
    user=db.query(models.User).filter(models.User.id == id).first()
    if not user:
        # response.status_code=status.HTTP_404_NOT_FOUND
        # return {'detail':f"Blog with the id {id} doesnt exist"}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id {id} dosent exist")
    return user

def destroy(id: int, db:Session):
    user = db.query(models.User).filter(models.User.id == id)
    if not user.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"User with id {id} doesn't exist")
    user.delete(synchronize_session=False)
    db.commit()
    return {"message": "Completed the deletion of the user"}