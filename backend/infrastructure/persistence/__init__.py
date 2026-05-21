"""SQLite repository implementations."""
from datetime import datetime
from typing import List, Optional
from uuid import UUID
from domain.entities import Comment, Post, User
from domain.repositories import CommentRepository, PostRepository, UserRepository
from infrastructure.database import get_db


class SQLitePostRepository(PostRepository):
    async def create(self, post: Post) -> Post:
        with get_db() as conn:
            conn.execute("INSERT INTO posts (id, title, content, slug, author_id, published, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (str(post.id), post.title, post.content, post.slug, str(post.author_id), post.published, post.created_at.isoformat(), post.updated_at.isoformat() if post.updated_at else None))
        return post

    async def get_by_id(self, post_id: UUID) -> Optional[Post]:
        with get_db() as conn:
            row = conn.execute("SELECT * FROM posts WHERE id = ?", (str(post_id),)).fetchone()
            return self._row_to_post(row) if row else None

    async def get_by_slug(self, slug: str) -> Optional[Post]:
        with get_db() as conn:
            row = conn.execute("SELECT * FROM posts WHERE slug = ?", (slug,)).fetchone()
            return self._row_to_post(row) if row else None

    async def get_all(self, published_only: bool = True, skip: int = 0, limit: int = 10) -> List[Post]:
        with get_db() as conn:
            query = "SELECT * FROM posts"
            params = []
            if published_only:
                query += " WHERE published = 1"
            query += " ORDER BY created_at DESC LIMIT ? OFFSET ?"
            params.extend([limit, skip])
            rows = conn.execute(query, params).fetchall()
            return [self._row_to_post(row) for row in rows]

    async def update(self, post: Post) -> Post:
        with get_db() as conn:
            conn.execute("UPDATE posts SET title = ?, content = ?, slug = ?, published = ?, updated_at = ? WHERE id = ?",
                (post.title, post.content, post.slug, post.published, datetime.utcnow().isoformat(), str(post.id)))
        return post

    async def delete(self, post_id: UUID) -> bool:
        with get_db() as conn:
            cursor = conn.execute("DELETE FROM posts WHERE id = ?", (str(post_id),))
            return cursor.rowcount > 0

    async def count(self, published_only: bool = True) -> int:
        with get_db() as conn:
            query = "SELECT COUNT(*) FROM posts"
            if published_only:
                query += " WHERE published = 1"
            return conn.execute(query).fetchone()[0]

    def _row_to_post(self, row) -> Post:
        return Post(id=UUID(row["id"]), title=row["title"], content=row["content"], slug=row["slug"],
            author_id=UUID(row["author_id"]), published=bool(row["published"]),
            created_at=datetime.fromisoformat(row["created_at"]),
            updated_at=datetime.fromisoformat(row["updated_at"]) if row["updated_at"] else None)


class SQLiteCommentRepository(CommentRepository):
    async def create(self, comment: Comment) -> Comment:
        with get_db() as conn:
            conn.execute("INSERT INTO comments (id, content, author_name, author_email, post_id, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (str(comment.id), comment.content, comment.author_name, comment.author_email, str(comment.post_id), comment.created_at.isoformat(), comment.updated_at.isoformat() if comment.updated_at else None))
        return comment

    async def get_by_id(self, comment_id: UUID) -> Optional[Comment]:
        with get_db() as conn:
            row = conn.execute("SELECT * FROM comments WHERE id = ?", (str(comment_id),)).fetchone()
            return self._row_to_comment(row) if row else None

    async def get_by_post_id(self, post_id: UUID, skip: int = 0, limit: int = 50) -> List[Comment]:
        with get_db() as conn:
            rows = conn.execute("SELECT * FROM comments WHERE post_id = ? ORDER BY created_at ASC LIMIT ? OFFSET ?", (str(post_id), limit, skip)).fetchall()
            return [self._row_to_comment(row) for row in rows]

    async def delete(self, comment_id: UUID) -> bool:
        with get_db() as conn:
            cursor = conn.execute("DELETE FROM comments WHERE id = ?", (str(comment_id),))
            return cursor.rowcount > 0

    async def count_by_post_id(self, post_id: UUID) -> int:
        with get_db() as conn:
            return conn.execute("SELECT COUNT(*) FROM comments WHERE post_id = ?", (str(post_id),)).fetchone()[0]

    def _row_to_comment(self, row) -> Comment:
        return Comment(id=UUID(row["id"]), content=row["content"], author_name=row["author_name"],
            author_email=row["author_email"], post_id=UUID(row["post_id"]),
            created_at=datetime.fromisoformat(row["created_at"]),
            updated_at=datetime.fromisoformat(row["updated_at"]) if row["updated_at"] else None)


class SQLiteUserRepository(UserRepository):
    async def create(self, user: User) -> User:
        with get_db() as conn:
            conn.execute("INSERT INTO users (id, username, email, display_name, bio, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                (str(user.id), user.username, user.email, user.display_name, user.bio, user.created_at.isoformat()))
        return user

    async def get_by_id(self, user_id: UUID) -> Optional[User]:
        with get_db() as conn:
            row = conn.execute("SELECT * FROM users WHERE id = ?", (str(user_id),)).fetchone()
            return self._row_to_user(row) if row else None

    async def get_by_username(self, username: str) -> Optional[User]:
        with get_db() as conn:
            row = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
            return self._row_to_user(row) if row else None

    async def get_by_email(self, email: str) -> Optional[User]:
        with get_db() as conn:
            row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
            return self._row_to_user(row) if row else None

    async def update(self, user: User) -> User:
        with get_db() as conn:
            conn.execute("UPDATE users SET display_name = ?, bio = ? WHERE id = ?", (user.display_name, user.bio, str(user.id)))
        return user

    async def delete(self, user_id: UUID) -> bool:
        with get_db() as conn:
            cursor = conn.execute("DELETE FROM users WHERE id = ?", (str(user_id),))
            return cursor.rowcount > 0

    def _row_to_user(self, row) -> User:
        return User(id=UUID(row["id"]), username=row["username"], email=row["email"],
            display_name=row["display_name"], bio=row["bio"], created_at=datetime.fromisoformat(row["created_at"]))
