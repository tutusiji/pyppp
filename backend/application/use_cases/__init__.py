"""Use cases for the application layer."""
from typing import List, Optional
from uuid import UUID
from application.dto import *
from domain.entities import Comment, Post, User
from domain.repositories import CommentRepository, PostRepository, UserRepository


class PostUseCases:
    def __init__(self, post_repo: PostRepository, comment_repo: CommentRepository):
        self.post_repo = post_repo
        self.comment_repo = comment_repo

    async def create_post(self, request: CreatePostRequest) -> PostResponse:
        post = Post.create(title=request.title, content=request.content, author_id=request.author_id, slug=request.slug)
        if request.published:
            post.publish()
        created = await self.post_repo.create(post)
        return self._to_response(created)

    async def get_post_by_id(self, post_id: UUID) -> Optional[PostResponse]:
        post = await self.post_repo.get_by_id(post_id)
        if not post:
            return None
        count = await self.comment_repo.count_by_post_id(post_id)
        return self._to_response(post, count)

    async def get_post_by_slug(self, slug: str) -> Optional[PostResponse]:
        post = await self.post_repo.get_by_slug(slug)
        if not post:
            return None
        count = await self.comment_repo.count_by_post_id(post.id)
        return self._to_response(post, count)

    async def list_posts(self, page: int = 1, page_size: int = 10, published_only: bool = True) -> PostListResponse:
        skip = (page - 1) * page_size
        posts = await self.post_repo.get_all(published_only=published_only, skip=skip, limit=page_size)
        total = await self.post_repo.count(published_only=published_only)
        return PostListResponse(posts=[self._to_response(p) for p in posts], total=total, page=page, page_size=page_size)

    async def update_post(self, post_id: UUID, request: UpdatePostRequest) -> Optional[PostResponse]:
        post = await self.post_repo.get_by_id(post_id)
        if not post:
            return None
        if request.title or request.content:
            post.update_content(request.title or post.title, request.content or post.content)
        if request.published is not None:
            post.publish() if request.published else post.unpublish()
        updated = await self.post_repo.update(post)
        return self._to_response(updated)

    async def delete_post(self, post_id: UUID) -> bool:
        return await self.post_repo.delete(post_id)

    async def publish_post(self, post_id: UUID) -> Optional[PostResponse]:
        post = await self.post_repo.get_by_id(post_id)
        if not post:
            return None
        post.publish()
        return self._to_response(await self.post_repo.update(post))

    async def unpublish_post(self, post_id: UUID) -> Optional[PostResponse]:
        post = await self.post_repo.get_by_id(post_id)
        if not post:
            return None
        post.unpublish()
        return self._to_response(await self.post_repo.update(post))

    def _to_response(self, post: Post, comment_count: int = 0) -> PostResponse:
        return PostResponse(id=post.id, title=post.title, content=post.content, slug=post.slug, author_id=post.author_id, published=post.published, created_at=post.created_at, updated_at=post.updated_at, comment_count=comment_count)


class CommentUseCases:
    def __init__(self, comment_repo: CommentRepository, post_repo: PostRepository):
        self.comment_repo = comment_repo
        self.post_repo = post_repo

    async def create_comment(self, request: CreateCommentRequest) -> Optional[CommentResponse]:
        post = await self.post_repo.get_by_id(request.post_id)
        if not post or not post.published:
            return None
        comment = Comment.create(content=request.content, author_name=request.author_name, author_email=request.author_email, post_id=request.post_id)
        created = await self.comment_repo.create(comment)
        return CommentResponse(id=created.id, content=created.content, author_name=created.author_name, author_email=created.author_email, post_id=created.post_id, created_at=created.created_at, updated_at=created.updated_at)

    async def get_comments_by_post_id(self, post_id: UUID, skip: int = 0, limit: int = 50) -> CommentListResponse:
        comments = await self.comment_repo.get_by_post_id(post_id, skip=skip, limit=limit)
        total = await self.comment_repo.count_by_post_id(post_id)
        return CommentListResponse(comments=[CommentResponse(id=c.id, content=c.content, author_name=c.author_name, author_email=c.author_email, post_id=c.post_id, created_at=c.created_at, updated_at=c.updated_at) for c in comments], total=total)

    async def delete_comment(self, comment_id: UUID) -> bool:
        return await self.comment_repo.delete(comment_id)


class UserUseCases:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def create_user(self, request: CreateUserRequest) -> UserResponse:
        user = User.create(username=request.username, email=request.email, display_name=request.display_name, bio=request.bio)
        created = await self.user_repo.create(user)
        return UserResponse(id=created.id, username=created.username, email=created.email, display_name=created.display_name, bio=created.bio, created_at=created.created_at)

    async def get_user_by_id(self, user_id: UUID) -> Optional[UserResponse]:
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            return None
        return UserResponse(id=user.id, username=user.username, email=user.email, display_name=user.display_name, bio=user.bio, created_at=user.created_at)

    async def get_user_by_username(self, username: str) -> Optional[UserResponse]:
        user = await self.user_repo.get_by_username(username)
        if not user:
            return None
        return UserResponse(id=user.id, username=user.username, email=user.email, display_name=user.display_name, bio=user.bio, created_at=user.created_at)

    async def update_user(self, user_id: UUID, request: UpdateUserRequest) -> Optional[UserResponse]:
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            return None
        if request.display_name:
            user.display_name = request.display_name
        if request.bio is not None:
            user.bio = request.bio
        updated = await self.user_repo.update(user)
        return UserResponse(id=updated.id, username=updated.username, email=updated.email, display_name=updated.display_name, bio=updated.bio, created_at=updated.created_at)

    async def delete_user(self, user_id: UUID) -> bool:
        return await self.user_repo.delete(user_id)
