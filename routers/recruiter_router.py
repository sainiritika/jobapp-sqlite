from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import User
from repository import recruiter_repository
import models
import oauth2
from schemas import JobUpdate
router = APIRouter(prefix="/recruiter", tags=["Recruiter"])


# =====================================
# GET MY JOBS
# =====================================

@router.get("/my-jobs")
def my_jobs(
    db: Session = Depends(get_db),
    current_user:models.User=Depends(oauth2.get_current_user)
):

    if current_user.Role != "Recruiter":
        raise HTTPException(status_code=403)

    return recruiter_repository.get_my_jobs(
        db,
        current_user.UserId
    )


# ==============================
# GET SINGLE JOB
# ==============================
@router.get("/job/{job_id}")
def get_job(
    job_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):
    job = recruiter_repository.get_job(db, current_user.UserId, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


# ==============================
# UPDATE JOB
# ==============================
@router.put("/update-job/{job_id}")
def update_job(
    job_id: int,
    job_data: JobUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user)
):
    updated = recruiter_repository.update_job(db, job_id, current_user.UserId, job_data.dict())
    if not updated:
        raise HTTPException(status_code=404, detail="Job not found")
    return {"message": "Job updated successfully"}


# =====================================
# DELETE JOB
# =====================================

@router.delete("/delete-job/{job_id}")
def delete_job(
    job_id: int,
    db: Session = Depends(get_db),
    current_user:models.User=Depends(oauth2.get_current_user)
):

    if current_user.Role != "Recruiter":
        raise HTTPException(status_code=403)

    return recruiter_repository.delete_job(
        db,
        current_user.UserId,
        job_id
    )


# =====================================
# VIEW APPLICATIONS
# =====================================

@router.get("/applications/{job_id}")
def view_applications(
    job_id: int,
    db: Session = Depends(get_db),
   current_user:models.User=Depends(oauth2.get_current_user)
):

    if current_user.Role != "Recruiter":
        raise HTTPException(status_code=403)

    return recruiter_repository.get_applications_for_job(
        db,
        current_user.UserId,
        job_id
    )


# =====================================
# UPDATE APPLICATION STATUS
# =====================================

@router.put("/application/status/{application_id}")
def change_status(
    application_id: int,
    new_status: str,
    db: Session = Depends(get_db),
    current_user:models.User=Depends(oauth2.get_current_user)
):

    if current_user.Role != "Recruiter":
        raise HTTPException(status_code=403)

    return recruiter_repository.update_application_status(
        db,
        current_user.UserId,
        application_id,
        new_status
    )


