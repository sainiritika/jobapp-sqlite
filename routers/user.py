from fastapi import APIRouter,Depends,HTTPException,UploadFile,Form,File
from sqlalchemy.orm import Session
import models
import os,shutil
from schemas import UserRegister,ChangePassword
from database import get_db
from repository.auth_repo import get_user_by_username,create_user,get_user_profile,update_user_profile,update_user_password
router=APIRouter(prefix="/user",tags=["User"])
import oauth2
UPLOADS_DIR="uploads/resumes"
os.makedirs(UPLOADS_DIR,exist_ok=True)

@router.post("/register")
def register_user(username:str=Form(...),email:str=Form(...),password:str=Form(...),role:str=Form(...),resume:UploadFile=File(None),db:Session=Depends(get_db)):
    
    resume_path=None
    if resume:
        file_path=f"{UPLOADS_DIR}/{resume.filename}"
        with open(file_path,"wb") as buffer:
          
            shutil.copyfileobj(resume.file,buffer)
        resume_path=file_path
    create_user(db,username,email,password,role,resume_path)
    
    return {"message":"User registered successfully"}

@router.get("/profile/me")
def view_my_profile(db:Session=Depends(get_db),current_user:models.User=Depends(oauth2.get_current_user)):
    user=get_user_profile(db,current_user.UserId)
    if not user:
        raise HTTPException(status_code=404,detail="User not Found")

    
    return {
        "username":user.UserName,
        "email":user.UserEmail,
        "role":user.Role,
        "resume_url": f"/{user.Resume_path}" if user.Resume_path else None
    
    }

# 🔹 UPDATE MY PROFILE
@router.post("/profile/update")
def update_my_profile(
    username: str = Form(...),
    email: str = Form(...),
    role: str = Form(...),
    resume: UploadFile = File(None),
    db: Session = Depends(get_db),
    current_user:models.User=Depends(oauth2.get_current_user)):
    resume_path = None

    if current_user.Role=="Candidate" and resume:
        #delete resume
        if current_user.Resume_path and os.path.exists(current_user.Resume_path):
            os.remove(current_user.Resume_path)
        file_path = f"{UPLOADS_DIR}/{current_user.UserId}_{resume.filename}"
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(resume.file, buffer)
        resume_path = file_path

        update_user_profile(
        db=db,
        user_id=current_user.UserId,
        username=username,
        email=email,
        role=role,
        resume_path=resume_path
        )

    return {"message": "Profile updated successfully"}

@router.post("/changepassword")
def change_password(request:ChangePassword,db:Session=Depends(get_db),current_user:models.User=Depends(oauth2.get_current_user)):
    if len(request.newpassword)<6:
        raise HTTPException(status_code=400, detail="Password too short")
    
    update_user_password(db,current_user,request.newpassword)
    return {"message":"Password updated successfully"}
