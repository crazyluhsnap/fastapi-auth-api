from fastapi import FastAPI, HTTPException
from supabase_client import supabase
from pydantic import BaseModel, EmailStr, Field
import traceback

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

class UserSignup(BaseModel):
    email:EmailStr=Field(
        ...,
        example="user@example.com",
        description="User Email Adress"
    )
    password: str=Field(
        ...,
        min_length=6,
        example="password123",
        description="Password (minimum 6 characters)"
    )

@app.get("/",
         summary="Get API information")
def home():
    return{
        "message": "Authentication API"
    }


@app.post(
    "/auth/signup",
    status_code=201,
    summary="Register a new user"
)
def signup(user: UserSignup):

    try:
        response=supabase.auth.sign_up(
            {
                "email":user.email,
                "password":user.password
            }
        )
        
        return{
            "message":"User registered successfully",
            "user":{
                "id":response.user.id,
                "email":response.user.email
            }
        }

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


    