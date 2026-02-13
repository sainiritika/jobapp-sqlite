from fastapi import APIRouter,Depends,HTTPException
from schemas import JobCreate
from sqlalchemy.orm import Session
from database import get_db
import models
import oauth2
from repository import job_repo
router=APIRouter(prefix="/jobs",tags=["Jobs"])

@router.post("/post-job")
def post_job(job:JobCreate,db:Session=Depends(get_db),current_user:models.User=Depends(oauth2.get_current_user)):
    if current_user.Role != "Recruiter":
        raise HTTPException(status_code=403, detail="Only recruiters can post jobs")

    new_job=job_repo.postjob(db,job,current_user.UserId)

    return {"message": "Job posted successfully"}

@router.get("/all")
def show_all_jobs(db:Session=Depends(get_db),current_user:models.User=Depends(oauth2.get_current_user)):
       if current_user.Role != "Candidate":
        raise HTTPException(status_code=403, detail="Only candidates can view jobs")

       return job_repo.get_all_jobs(db, current_user.UserId)
@router.post("/apply/{job_id}")
def apply_for_jobs(job_id:int,db:Session=Depends(get_db),current_user:models.User=Depends(oauth2.get_current_user)):
    if current_user.Role != "Candidate":
        raise HTTPException(status_code=403, detail="Only candidates can apply")

    return job_repo.apply_job(db, job_id, current_user.UserId)