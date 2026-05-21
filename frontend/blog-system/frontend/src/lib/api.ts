import {
  Post,
  PostListResponse,
  Comment,
  CommentListResponse,
  User,
  CreatePostRequest,
  UpdatePostRequest,
  CreateCommentRequest,
  CreateUserRequest,
} from "@/types";

const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api";

async function fetchApi<T>(
  endpoint: string,
  options?: RequestInit
): Promise<T> {
  const url = `${API_BASE}${endpoint}`;
  const response = await fetch(url, {
    headers: {
      "Content-Type": "application/json",
      ...options?.headers,
    },
    ...options,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(error.detail || `API error: ${response.status}`);
  }

  if (response.status === 204) {
    return {} as T;
  }

  return response.json();
}

// Posts API
export const postsApi = {
  list: (page = 1, pageSize = 10, publishedOnly = true) =>
    fetchApi<PostListResponse>(
      `/posts?page=${page}&page_size=${pageSize}&published_only=${publishedOnly}`
    ),

  getById: (id: string) => fetchApi<Post>(`/posts/${id}`),

  getBySlug: (slug: string) => fetchApi<Post>(`/posts/slug/${slug}`),

  create: (data: CreatePostRequest) =>
    fetchApi<Post>("/posts", {
      method: "POST",
      body: JSON.stringify(data),
    }),

  update: (id: string, data: UpdatePostRequest) =>
    fetchApi<Post>(`/posts/${id}`, {
      method: "PUT",
      body: JSON.stringify(data),
    }),

  delete: (id: string) =>
    fetchApi<void>(`/posts/${id}`, {
      method: "DELETE",
    }),

  publish: (id: string) =>
    fetchApi<Post>(`/posts/${id}/publish`, {
      method: "POST",
    }),

  unpublish: (id: string) =>
    fetchApi<Post>(`/posts/${id}/unpublish`, {
      method: "POST",
    }),
};

// Comments API
export const commentsApi = {
  getByPostId: (postId: string, skip = 0, limit = 50) =>
    fetchApi<CommentListResponse>(
      `/comments/post/${postId}?skip=${skip}&limit=${limit}`
    ),

  create: (data: CreateCommentRequest) =>
    fetchApi<Comment>("/comments", {
      method: "POST",
      body: JSON.stringify(data),
    }),

  delete: (id: string) =>
    fetchApi<void>(`/comments/${id}`, {
      method: "DELETE",
    }),
};

// Users API
export const usersApi = {
  getById: (id: string) => fetchApi<User>(`/users/${id}`),

  getByUsername: (username: string) =>
    fetchApi<User>(`/users/username/${username}`),

  create: (data: CreateUserRequest) =>
    fetchApi<User>("/users", {
      method: "POST",
      body: JSON.stringify(data),
    }),
};
