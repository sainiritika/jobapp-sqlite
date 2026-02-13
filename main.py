# welcome git
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import models
from database import engine
from routers import user,authentication,job,recruiter_router,candidate_router
app=FastAPI()
models.Base.metadata.create_all(engine) 

app.include_router(user.router)
app.include_router(authentication.router)
app.include_router(job.router)
app.include_router(recruiter_router.router)
app.include_router(candidate_router.router)
app.mount("/uploads",StaticFiles(directory="uploads"),name="uploads")
app.mount("/",StaticFiles(directory="static",html=True),name="static")

# ✅ Serve uploads folder
#app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# ✅ Serve static html files
#app.mount("/static", StaticFiles(directory="static"), name="static")