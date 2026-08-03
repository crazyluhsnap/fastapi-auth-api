from fastapi import FastAPI, HTTPException
from supabase_client import supabase

app=FastAPI(
    title="FastAPI Auth API",
    description="""
A RESTful Authentication API built using FastAPI
and Supabase Authentication.

Features:
- User Signup
- User Login
- User Logout
- Protected Routes
""",
    version="1.0.0"
)

@app.get("/",
         summary="Get API information")
def home():
    return{
        "message": "Authentication API"
    }