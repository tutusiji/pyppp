"""Main FastAPI application."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from infrastructure.database import init_db
from infrastructure.persistence import SQLiteCommentRepository, SQLitePostRepository, SQLiteUserRepository
from application.use_cases import CommentUseCases, PostUseCases, UserUseCases
from interface.api import comments, posts, users


def create_app() -> FastAPI:
    app = FastAPI(title="Blog API", description="A blog system built with DDD architecture", version="1.0.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    init_db()

    post_repo = SQLitePostRepository()
    comment_repo = SQLiteCommentRepository()
    user_repo = SQLiteUserRepository()

    post_use_cases = PostUseCases(post_repo, comment_repo)
    comment_use_cases = CommentUseCases(comment_repo, post_repo)
    user_use_cases = UserUseCases(user_repo)

    posts.set_post_use_cases(post_use_cases)
    comments.set_comment_use_cases(comment_use_cases)
    users.set_user_use_cases(user_use_cases)

    app.include_router(posts.router, prefix="/api")
    app.include_router(comments.router, prefix="/api")
    app.include_router(users.router, prefix="/api")

    @app.get("/")
    async def root():
        return {"message": "Blog API", "docs": "/docs", "version": "1.0.0"}

    @app.get("/health")
    async def health():
        return {"status": "healthy"}

    return app


app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
