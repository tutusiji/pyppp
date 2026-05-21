"""FastAPI router for comments."""
from uuid import UUID
from fastapi import APIRouter, HTTPException, Query
from application.dto import CommentListResponse, CommentResponse, CreateCommentRequest
from application.use_cases import CommentUseCases

router = APIRouter(prefix="/comments", tags=["comments"])
comment_use_cases: CommentUseCases = None

def set_comment_use_cases(use_cases: CommentUseCases) -> None:
    global comment_use_cases
    comment_use_cases = use_cases

@router.post("", response_model=CommentResponse, status_code=201)
async def create_comment(request: CreateCommentRequest) -> CommentResponse:
    comment = await comment_use_cases.create_comment(request)
    if not comment:
        raise HTTPException(status_code=404, detail="Post not found or not published")
    return comment

@router.get("/post/{post_id}", response_model=CommentListResponse)
async def get_comments_by_post(post_id: UUID, skip: int = Query(0, ge=0), limit: int = Query(50, ge=1, le=100)) -> CommentListResponse:
    return await comment_use_cases.get_comments_by_post_id(post_id, skip=skip, limit=limit)

@router.delete("/{comment_id}", status_code=204)
async def delete_comment(comment_id: UUID) -> None:
    if not await comment_use_cases.delete_comment(comment_id):
        raise HTTPException(status_code=404, detail="Comment not found")
