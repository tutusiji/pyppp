"""FastAPI router for posts."""
from uuid import UUID
from fastapi import APIRouter, HTTPException, Query
from application.dto import CreatePostRequest, PostListResponse, PostResponse, UpdatePostRequest
from application.use_cases import PostUseCases

router = APIRouter(prefix="/posts", tags=["posts"])
post_use_cases: PostUseCases = None

def set_post_use_cases(use_cases: PostUseCases) -> None:
    global post_use_cases
    post_use_cases = use_cases

@router.post("", response_model=PostResponse, status_code=201)
async def create_post(request: CreatePostRequest) -> PostResponse:
    return await post_use_cases.create_post(request)

@router.get("", response_model=PostListResponse)
async def list_posts(page: int = Query(1, ge=1), page_size: int = Query(10, ge=1, le=100), published_only: bool = Query(True)) -> PostListResponse:
    return await post_use_cases.list_posts(page=page, page_size=page_size, published_only=published_only)

@router.get("/{post_id}", response_model=PostResponse)
async def get_post(post_id: UUID) -> PostResponse:
    post = await post_use_cases.get_post_by_id(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.get("/slug/{slug}", response_model=PostResponse)
async def get_post_by_slug(slug: str) -> PostResponse:
    post = await post_use_cases.get_post_by_slug(slug)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.put("/{post_id}", response_model=PostResponse)
async def update_post(post_id: UUID, request: UpdatePostRequest) -> PostResponse:
    post = await post_use_cases.update_post(post_id, request)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.delete("/{post_id}", status_code=204)
async def delete_post(post_id: UUID) -> None:
    if not await post_use_cases.delete_post(post_id):
        raise HTTPException(status_code=404, detail="Post not found")

@router.post("/{post_id}/publish", response_model=PostResponse)
async def publish_post(post_id: UUID) -> PostResponse:
    post = await post_use_cases.publish_post(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@router.post("/{post_id}/unpublish", response_model=PostResponse)
async def unpublish_post(post_id: UUID) -> PostResponse:
    post = await post_use_cases.unpublish_post(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post
