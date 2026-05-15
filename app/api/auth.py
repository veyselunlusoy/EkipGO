from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel

router = APIRouter(prefix="/auth", tags=["Authentication"])

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

@router.post("/login", response_model=TokenResponse)
async def login(request: LoginRequest):
    # Dummy authentication for now
    if request.username == "admin" and request.password == "admin":
        return TokenResponse(access_token="fake-jwt-token")
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

@router.post("/refresh", response_model=TokenResponse)
async def refresh():
    return TokenResponse(access_token="refreshed-fake-jwt-token")
