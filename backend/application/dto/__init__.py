"""Data Transfer Objects for the application layer."""
from datetime import datetime
from typing import List, Optional
from uuid import UUID
from pydantic import BaseModel, EmailStr, Field


class CreatePostRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    content: str = Field(..., min_length=1)
    author_id: UUID
    slug: Optional[str] = None
    published: bool = False


class UpdatePostRequest(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    content: Optional[str] = Field(None, min_length=1)
    published: Optional[bool] = None


class PostResponse(BaseModel):
    id: UUID
    title: str
    content: str
    slug: str
    author_id: UUID
    published: bool
    created_at: datetime
    updated_at: Optional[datetime] = None
    comment_count: int = 0

    class Config:
        from_attributes = True


class PostListResponse(BaseModel):
    posts: List[PostResponse]
    total: int
    page: int
    page_size: int


class CreateCommentRequest(BaseModel):
    content: str = Field(..., min_length=1, max_length=2000)
    author_name: str = Field(..., min_length=1, max_length=100)
    author_email: EmailStr
    post_id: UUID


class CommentResponse(BaseModel):
    id: UUID
    content: str
    author_name: str
    author_email: str
    post_id: UUID
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class CommentListResponse(BaseModel):
    comments: List[CommentResponse]
    total: int


class CreateUserRequest(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    display_name: str = Field(..., min_length=1, max_length=100)
    bio: Optional[str] = Field(None, max_length=500)


class UpdateUserRequest(BaseModel):
    display_name: Optional[str] = Field(None, min_length=1, max_length=100)
    bio: Optional[str] = Field(None, max_length=500)


class UserResponse(BaseModel):
    id: UUID
    username: str
    email: str
    display_name: str
    bio: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
