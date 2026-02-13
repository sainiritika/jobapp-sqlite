from pydantic import BaseModel
from typing import Optional
from datetime import date
class User(BaseModel):
    UserName:str
    Password:str
    UserEmail:str
    Role:str
    class config:
        from_attributes=True
class ChangePassword(BaseModel):
    newpassword:str
    class config:
        from_attributes=True
class UserRegister(BaseModel):
    username: str
    email: str
    password: str
    role: str
    class config:
        from_attributes=True
class UserProfile(BaseModel):
    username: str
    email: str
    password: str
    role: str
    resume:Optional[str]
    class config:
        from_attributes=True

class JobCreate(BaseModel):
    JobTitle:str
    JobDescription:str
    CompanyName:str
    Location:str
    JobType:str
    ExperienceReq:int 
    Salary:str
    LastDateToApply:date

    class config:
        from_attributes=True

class JobUpdate(BaseModel):
    JobTitle: str
    CompanyName: str
    Location: str
    Salary: str
    JobDescription:str
    class config:
        from_attributes=True
class JobResponse(BaseModel):
    JobId:int
    JobTitle:str
    Status:str
    PostedDate:date   
    Recruiter_Id:int
    class config:
        from_attributes=True
class UserUpdate(BaseModel):
    username: str
    email: str
    password: str
    role: str
    
class Token(BaseModel):
    access_token:str
    token_type:str
    role:Optional[str]=None


class TokenData(BaseModel):
    user_id:int | None=None
    role:Optional[str]=None