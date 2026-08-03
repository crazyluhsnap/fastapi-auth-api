from fastapi import FastAPI, HTTPException
from supabase_client import supabase
from pydantic import BaseModel, EmailStr, Field
from fastapi import Depends
from fastapi.security import HTTPBearer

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

security=HTTPBearer()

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

class UserLogin(BaseModel):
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


@app.post(
    "/auth/login",
    status_code=200,
    summary="Login user"
)
def login(user: UserLogin):
    try:
        response=supabase.auth.sign_in_with_password(
            {
                "email": str(user.email),
                "password":user.password
            }
        )
        
        return{
            "message":"Login successful",
            "user":{
                "id":response.user.id,
                "email":response.user.email
            },
            "access_token":response.session.access_token
        }

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@app.get(
    "/auth/me",
    summary="Get current user"
)
def get_current_user(
    credentials=Depends(security)
):
    try:
        response=supabase.auth.get_user(credentials.credentials)
        return{
            "id":response.user.id,
            "email":response.user.email
        }
    except Exception as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )

@app.post(
    "/auth/logout",
    status_code=200,
    summary="Logout user"
)
def logout():
    supabase.auth.sign_out()

    return {
        "message": "Logged out successfully"
    }