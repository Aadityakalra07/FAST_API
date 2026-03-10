from fastapi import APIRouter,Depends,status,HTTPException
from .. import schemas,database,models
from typing import List
from sqlalchemy.orm import Session
from .. repository import blog
from ..Oauth2 import get_current_user   # example function/class
router=APIRouter(
    # can also use prefix in this so in every route we can remove the 'blog' but it dosent feel readable to me so not doing it 
    tags=['blogs']
)

@router.get('/blog',response_model=List[schemas.showBlog], )
def all(db:Session=Depends(database.get_db),current_user: schemas.User=Depends(get_current_user)):
    return blog.get_all(db)

@router.post('/blog', status_code=status.HTTP_201_CREATED, )
def create(request:schemas.Blog, db:Session=Depends(database.get_db),current_user: schemas.User=Depends(get_current_user)):
    return blog.create(request,db)

@router.delete('/blog/{id}', status_code=200 )
def destroy(id: int, db: Session = Depends(database.get_db),current_user: schemas.User=Depends(get_current_user)):
    return blog.destroy(id,db)


@router.put('/blog/{id}', status_code=status.HTTP_202_ACCEPTED, )
def update(id: int, request: schemas.Blog, db: Session = Depends(database.get_db),current_user: schemas.User=Depends(get_current_user)):
    return blog.update(id,request,db)

@router.get('/blog/{id}',status_code=200, response_model=schemas.showBlog, )
def show(id: int, db:Session=Depends(database.get_db), status_code=200,current_user: schemas.User=Depends(get_current_user)):
    return blog.show(id,db)
