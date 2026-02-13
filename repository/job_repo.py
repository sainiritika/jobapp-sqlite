from datetime import date
from models import Job,Application
from sqlalchemy.orm import Session
from schemas import JobCreate
def postjob(db:Session,job:JobCreate,recruiter_id:int):
    posted_date=date.today()
    if job.LastDateToApply>=posted_date:
        status="Open"
    else:
        status="Closed"

    new_job=Job(
        JobTitle=job.JobTitle,
        CompanyName=job.CompanyName,
        Location=job.Location,
        JobType=job.JobType,
        ExperienceReq=job.ExperienceReq,
        Salary=job.Salary,
        JobDescription=job.JobDescription,
        PostedDate=posted_date,
        LastDateToApply=job.LastDateToApply,
        Status=status,
        Recruiter_Id=recruiter_id
    )
    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return new_job

def get_all_jobs(db:Session,candidate_id:int):
 
    jobs = db.query(Job).all()
    result = []

    for job in jobs:

        # Check if expired
        if job.LastDateToApply < date.today():
            action = "Expired"

        else:
            # Check if already applied
            application = db.query(Application).filter(
                Application.User_Id == candidate_id,
                Application.Job_Id == job.JobId
            ).first()

            if application:
                action = "Applied"
            else:
                action = "Apply"

        result.append({
            "JobId": job.JobId,
            "JobTitle": job.JobTitle,
            "JobDescription": job.JobDescription,
            "CompanyName": job.CompanyName,
            "Location": job.Location,
            "JobType": job.JobType,
            "ExperienceReq": job.ExperienceReq,
            "Salary": job.Salary,
            "PostedDate": job.PostedDate,
            "LastDateToApply": job.LastDateToApply,
            "Status": job.Status,
            "Action": action
        })

    return result

def apply_job(db: Session, job_id: int, candidate_id: int):

    job = db.query(Job).filter(Job.JobId == job_id).first()

    if not job:
        return {"error": "Job not found"}

    # Prevent applying to expired job
    if job.LastDateToApply < date.today():
        return {"error": "Job expired"}

    # Check already applied
    existing = db.query(Application).filter(
        Application.User_Id == candidate_id,
        Application.Job_Id == job_id
    ).first()

    if existing:
        return existing

    new_application = Application(
        User_Id=candidate_id,
        Job_Id=job_id
    )

    db.add(new_application)
    db.commit()
    db.refresh(new_application)

    return new_application
