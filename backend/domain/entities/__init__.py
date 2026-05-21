"""Domain entities for the blog system."""
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional
from uuid import UUID, uuid4


@dataclass
class Comment:
    """Comment entity."""
    id: UUID
    content: str
    author_name: str
    author_email: str
    post_id: UUID
    created_at: datetime
    updated_at: Optional[datetime] = None

    @classmethod
    def create(cls, content: str, author_name: str, author_email: str, post_id: UUID) -> "Comment":
        return cls(id=uuid4(), content=content, author_name=author_name, author_email=author_email, post_id=post_id, created_at=datetime.utcnow())


@dataclass
class Post:
    """Post aggregate root."""
    id: UUID
    title: str
    content: str
    slug: str
    author_id: UUID
    published: bool = False
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None
    comments: List[Comment] = field(default_factory=list)

    @classmethod
    def create(cls, title: str, content: str, author_id: UUID, slug: Optional[str] = None) -> "Post":
        if slug is None:
            import re
            slug = title.lower().strip()
            slug = re.sub(r'[^\w\s-]', '', slug)
            slug = re.sub(r'[\s_-]+', '-', slug)
            slug = re.sub(r'^-+|-+$', '', slug)
        return cls(id=uuid4(), title=title, content=content, slug=slug, author_id=author_id, created_at=datetime.utcnow())

    def publish(self) -> None:
        self.published = True
        self.updated_at = datetime.utcnow()

    def unpublish(self) -> None:
        self.published = False
        self.updated_at = datetime.utcnow()

    def update_content(self, title: str, content: str) -> None:
        self.title = title
        self.content = content
        self.updated_at = datetime.utcnow()


@dataclass
class User:
    """User entity."""
    id: UUID
    username: str
    email: str
    display_name: str
    bio: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.utcnow)

    @classmethod
    def create(cls, username: str, email: str, display_name: str, bio: Optional[str] = None) -> "User":
        return cls(id=uuid4(), username=username, email=email, display_name=display_name, bio=bio, created_at=datetime.utcnow())
