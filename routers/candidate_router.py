from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import User
from repository import candidate_repository
import models
import oauth2

router = APIRouter(prefix="/candidate", tags=["Candidate"])


# =====================================
# GET MY JOBS
# =====================================

@router.get("/my-jobs")
def my_jobs(
    db: Session = Depends(get_db),
    current_user:models.User=Depends(oauth2.get_current_user)
):

    if current_user.Role != "Candidate":
        raise HTTPException(status_code=403)

    return candidate_repository.get_my_jobs(
        db,
        current_user.UserId
    )
@router.get("/application-stats")
def candidate_stats(db:Session=Depends(get_db),
                    current_user:models.User=Depends(oauth2.get_current_user)):
    return candidate_repository.getmystatus(db,current_user.UserId)