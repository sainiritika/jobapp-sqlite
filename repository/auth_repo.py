from models import User
from sqlalchemy.orm import Session
from repository.password import hash_password
def get_user_by_username(db:Session,username:str):
    return db.query(User).filter(User.UserName==username).first()

def create_user(db:Session,username:str,email:str,password:str,role:str,resume_path:str):
    new_user=User(UserName=username,UserEmail=email,Password=hash_password(password),Role=role,Resume_path=resume_path)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
def get_user_profile(db:Session,id:int):
    return db.query(User).filter(User.UserId==id).first()
def update_user_password(db:Session,user:User,new_password:str):
    user.Password=hash_password(new_password)
    db.commit()
    db.refresh(user)
    return user

def update_user_profile(
    db: Session,
    user_id: int,
    username: str,
    email: str,
    role: str,
    resume_path: str | None = None
):
    user = db.query(User).filter(User.UserId == user_id).first()

    user.UserName= username
    user.UserEmail= email
    user.Role = role

    if resume_path:
        user.Resume_path = resume_path

    db.commit()
    db.refresh(user)
    return user