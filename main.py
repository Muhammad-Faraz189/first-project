from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from routes import student_routes, analytic_routes, user_routes
import os   
load_dotenv()




app = FastAPI(
    title="Login and Agent Management API",
    description="API for managing user logins and agent information",
    version="1.0.0",
    docs_url="/docs",          
    redoc_url="/redoc"         
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(student_routes.student_router, prefix="/students", tags=["Student"])
app.include_router(analytic_routes.analytics_router, prefix="/analytics", tags=["Analytics"])
app.include_router(user_routes.user_router, prefix="/user", tags=["User Management"])

