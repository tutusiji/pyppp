export interface User {
  id: string;
  username: string;
  email: string;
  display_name: string;
  bio?: string;
  created_at: string;
}

export interface Post {
  id: string;
  title: string;
  content: string;
  slug: string;
  author_id: string;
  published: boolean;
  created_at: string;
  updated_at?: string;
  comment_count: number;
}

export interface Comment {
  id: string;
  content: string;
  author_name: string;
  author_email: string;
  post_id: string;
  created_at: string;
  updated_at?: string;
}

export interface PostListResponse {
  posts: Post[];
  total: number;
  page: number;
  page_size: number;
}

export interface CommentListResponse {
  comments: Comment[];
  total: number;
}

export interface CreatePostRequest {
  title: string;
  content: string;
  author_id: string;
  slug?: string;
  published?: boolean;
}

export interface UpdatePostRequest {
  title?: string;
  content?: string;
  published?: boolean;
}

export interface CreateCommentRequest {
  content: string;
  author_name: string;
  author_email: string;
  post_id: string;
}

export interface CreateUserRequest {
  username: string;
  email: string;
  display_name: string;
  bio?: string;
}
