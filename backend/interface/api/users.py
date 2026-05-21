"""FastAPI router for users."""
from uuid import UUID
from fastapi import APIRouter, HTTPException
from application.dto import CreateUserRequest, UpdateUserRequest, UserResponse
from application.use_cases import UserUseCases

router = APIRouter(prefix="/users", tags=["users"])
user_use_cases: UserUseCases = None

def set_user_use_cases(use_cases: UserUseCases) -> None:
    global user_use_cases
    user_use_cases = use_cases

@router.post("", response_model=UserResponse, status_code=201)
async def create_user(request: CreateUserRequest) -> UserResponse:
    return await user_use_cases.create_user(request)

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: UUID) -> UserResponse:
    user = await user_use_cases.get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.get("/username/{username}", response_model=UserResponse)
async def get_user_by_username(username: str) -> UserResponse:
    user = await user_use_cases.get_user_by_username(username)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.put("/{user_id}", response_model=UserResponse)
async def update_user(user_id: UUID, request: UpdateUserRequest) -> UserResponse:
    user = await user_use_cases.update_user(user_id, request)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.delete("/{user_id}", status_code=204)
async def delete_user(user_id: UUID) -> None:
    if not await user_use_cases.delete_user(user_id):
        raise HTTPException(status_code=404, detail="User not found")
