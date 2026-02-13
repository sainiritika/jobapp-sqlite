from fastapi import Depends, HTTPException, status 
from fastapi.security import OAuth2PasswordBearer 
from sqlalchemy.orm import Session
import jwttoken 
import models 
from database import get_db 
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login") 
def get_current_user( token: str = Depends(oauth2_scheme), db: Session = Depends(get_db) ): 
    credentials_exception = HTTPException( status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate credentials", headers={"WWW-Authenticate": "Bearer"}, ) 
    # 1️⃣ Decode & validate token 
    token_data = jwttoken.verify_token(token, credentials_exception)
     # 2️⃣ Fetch author from DB 
    user = db.query(models.User).filter( models.User.UserId == token_data.user_id ).first()
    if user is None: 
        raise credentials_exception
    return user # ✅ RETURN DB MODEL