from database import Base
from sqlalchemy.orm import relationship
from sqlalchemy import Column,Integer,String,ForeignKey,Date
from datetime import date
class User(Base):
    __tablename__="Users"
    UserId=Column(Integer,primary_key=True)
    UserName=Column(String,unique=True)
    Password=Column(String)
    UserEmail=Column(String)
    Role=Column(String)
    applications=relationship("Application",back_populates="user")
    jobs=relationship("Job",back_populates="recruiter")
    Resume_path=Column(String,nullable=True)

class Job(Base):
    __tablename__="Jobs"
    JobId=Column(Integer,primary_key=True)
    JobTitle=Column(String)
    JobDescription=Column(String)
    CompanyName=Column(String)
    Location=Column(String)
    JobType=Column(String)
    ExperienceReq=Column(Integer)
    Salary=Column(String)
    LastDateToApply=Column(Date)
    PostedDate=Column(Date,default=date.today)
    Status=Column(String)
    Recruiter_Id=Column(Integer,ForeignKey("Users.UserId"))
    recruiter=relationship("User",back_populates="jobs")
    applications=relationship("Application",back_populates="job",cascade="all,delete") # to auto delete applications
class Application(Base):
    __tablename__="Applications"
    ApplicationId=Column(Integer,primary_key=True)
    User_Id=Column(Integer,ForeignKey("Users.UserId"))
    Job_Id=Column(Integer,ForeignKey("Jobs.JobId"))
    AppliedDate=Column(Date,default=date.today)
    status=Column(String,default="Applied")
    user=relationship("User",back_populates="applications")
    job=relationship("Job",back_populates="applications")