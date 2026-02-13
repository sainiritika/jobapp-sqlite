from sqlalchemy.orm import Session
from models import Job, Application, User


# =====================================
# GET RECRUITER JOBS
# =====================================

def get_my_jobs(db: Session, candidate_id: int):

    applications = db.query(Application).filter(
        Application.User_Id== candidate_id
    ).all()

    result = []

    for application in applications:
        result.append({
           
            "JobTitle": application.job.JobTitle,
            "CompanyName": application.job.CompanyName,
           "Location":application.job.Location,
            "AppliedDate": application.AppliedDate.strftime("%Y-%m-%d"),
            "Status": application.status

        })

    return result

def getmystatus(db:Session,candidate_id:int):
    total=db.query(Application).filter(Application.User_Id==candidate_id).count()
    shortlisted = db.query(Application).filter(
        Application.User_Id == candidate_id,
        Application.status == "Shortlisted"
    ).count()

    under_review = db.query(Application).filter(
        Application.User_Id == candidate_id,
        Application.status == "Under Review"
    ).count()

    rejected = db.query(Application).filter(
        Application.User_Id == candidate_id,
        Application.status == "Rejected"
    ).count()

    interview = db.query(Application).filter(
        Application.User_Id == candidate_id,
        Application.status == "Interview Scheduled"
    ).count()

    return {
        "applied": total,
        "shortlisted": shortlisted,
        "under_review": under_review,
        "rejected": rejected,
        "interview": interview
    }