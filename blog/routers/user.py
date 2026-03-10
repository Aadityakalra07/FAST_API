from fastapi import APIRouter,HTTPException,Depends,status,Response
from .. import database,schemas,models,hashing
from sqlalchemy.orm import Session 
from ..repository import user
from passlib.context import CryptContext
router=APIRouter(
    # can also use prefix in this so in every route we can remove the 'blog' but it dosent feel readable to me so not doing it 
    tags=['users']
)

pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")

@router.post('/user',response_model=schemas.showUser, )
def create_user(request: schemas.User, db: Session = Depends(database.get_db)):
    return user.create(request,db)
    

@router.get('/user/{id}',status_code=200, response_model=schemas.showUser, )
def show(id,response:Response, db:Session=Depends(database.get_db), status_code=200):
    return user.show(id,db)

@router.delete('/user/{id}', status_code=200, )
def destroy(id, db: Session = Depends(database.get_db)):
    return user.destroy(id,db)