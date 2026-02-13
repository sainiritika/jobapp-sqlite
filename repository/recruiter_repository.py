from sqlalchemy.orm import Session
from models import Job, Application, User


# =====================================
# GET RECRUITER JOBS
# =====================================

def get_my_jobs(db: Session, recruiter_id: int):

    jobs = db.query(Job).filter(
        Job.Recruiter_Id == recruiter_id
    ).all()

    result = []

    for job in jobs:
        result.append({
            "JobId": job.JobId,
            "JobTitle": job.JobTitle,
            "CompanyName": job.CompanyName,
            "application_count": len(job.applications)
        })

    return result

# =====================================
# DELETE JOB (CASCADE APPLICATIONS)
# =====================================

def delete_job(db: Session, recruiter_id: int, job_id: int):

    job = db.query(Job).filter(
        Job.JobId == job_id,
        Job.Recruiter_Id == recruiter_id
    ).first()

    if not job:
        return {"error": "Job not found"}

    db.delete(job)
    db.commit()

    return {"message": "Job deleted successfully"}


# =====================================
# GET APPLICATIONS FOR A JOB
# =====================================

def get_applications_for_job(db: Session, recruiter_id: int, job_id: int):

    job = db.query(Job).filter(
        Job.JobId == job_id,
        Job.Recruiter_Id == recruiter_id
    ).first()

    if not job:
        return {"error": "Job not found"}

    applications = db.query(Application).filter(
        Application.Job_Id == job_id
    ).all()

    result = []

    for app in applications:

        candidate = db.query(User).filter(
            User.UserId == app.User_Id
        ).first()

        result.append({
            "ApplicationId": app.ApplicationId,
            "CandidateName": candidate.UserName,
            "Email": candidate.UserEmail,
            "ResumePath": candidate.Resume_path,
            "AppliedDate": app.AppliedDate,
            "Status": app.status
        })

    return result


# =====================================
# UPDATE APPLICATION STATUS
# =====================================

def update_application_status(
    db: Session,
    recruiter_id: int,
    application_id: int,
    new_status: str
):

    application = db.query(Application).join(Job).filter(
        Application.ApplicationId == application_id,
        Job.Recruiter_Id == recruiter_id
    ).first()

    if not application:
        return {"error": "Application not found"}

    application.status = new_status

    db.commit()
    db.refresh(application)

    return {"message": "Status updated"}


# ==============================
# GET SINGLE JOB
# ==============================
def get_job(db: Session, recruiter_id: int, job_id: int):
    job = db.query(Job).filter(
        Job.JobId == job_id,
        Job.Recruiter_Id == recruiter_id
    ).first()
    return job


# ==============================
# UPDATE JOB
# ==============================
def update_job(db: Session, job_id: int, recruiter_id: int, data: dict):
    job = db.query(Job).filter(
        Job.JobId == job_id,
        Job.Recruiter_Id == recruiter_id
    ).first()
    if not job:
        return None
    job.JobTitle = data.get("JobTitle")
    job.CompanyName = data.get("CompanyName")
    job.Location = data.get("Location")
    job.Salary = data.get("Salary")
    job.JobDescription=data.get("JobDescription")
    db.commit()
    db.refresh(job)
    return job
