from fastapi import APIRouter,Depends,HTTPException,status
from fastapi.security import OAuth2PasswordRequestForm
import database,models,schemas
from sqlalchemy.orm import Session
import jwttoken
from repository.password import verify_password
router=APIRouter(tags=["Authentication"])
@router.post('/login')
def login(request:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(database.get_db)):
    user=db.query(models.User).filter(models.User.UserEmail==request.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Invalid Credentials')
    if not verify_password(user.Password,request.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Invalid Password')
    access_token=jwttoken.create_access_token(data={"sub":user.UserEmail,"role":user.Role,"user_id":user.UserId})
    return {"access_token":access_token,"token_type":"bearer","user_name":user.UserName,"role":user.Role}