# Blog System with DDD Architecture

A full-stack blog system built with:
- **Backend**: Python FastAPI with Domain-Driven Design (DDD)
- **Frontend**: React Next.js with TypeScript
- **Database**: SQLite

## Project Structure

```
blog-system/
├── backend/                    # FastAPI backend
│   ├── domain/                 # Domain Layer (core business logic)
│   │   ├── entities/          # Domain entities (Post, Comment, User)
│   │   └── repositories/      # Repository interfaces
│   ├── application/           # Application Layer (use cases)
│   │   ├── use_cases/         # Application use cases
│   │   └── dto/               # Data Transfer Objects
│   ├── infrastructure/        # Infrastructure Layer
│   │   ├── persistence/       # SQLite repository implementations
│   │   └── database.py        # Database connection setup
│   ├── interface/             # Interface Layer (API)
│   │   └── api/               # FastAPI routers
│   ├── main.py                # Application entry point
│   └── requirements.txt       # Python dependencies
└── frontend/                  # Next.js frontend
    └── src/
        ├── app/               # Next.js app directory
        ├── lib/               # API client
        └── types/             # TypeScript types
```

## DDD Architecture

### Domain Layer
- **Entities**: Core business objects (Post, Comment, User)
- **Repository Interfaces**: Abstract contracts for data access

### Application Layer
- **Use Cases**: Application-specific business logic
- **DTOs**: Data transfer objects for API communication

### Infrastructure Layer
- **Persistence**: SQLite repository implementations
- **Database**: Connection management

### Interface Layer
- **API**: FastAPI routers and endpoints

## Getting Started

### Prerequisites

- Python 3.9+
- Node.js 18+
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd blog-system/backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the backend server:
   ```bash
   python main.py
   ```

   The API will be available at `http://localhost:8000`
   API documentation: `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd blog-system/frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create a `.env.local` file:
   ```
   NEXT_PUBLIC_API_URL=http://localhost:8000/api
   ```

4. Run the development server:
   ```bash
   npm run dev
   ```

   The frontend will be available at `http://localhost:3000`

## API Endpoints

### Posts
- `GET /api/posts` - List all posts
- `POST /api/posts` - Create a new post
- `GET /api/posts/{id}` - Get post by ID
- `GET /api/posts/slug/{slug}` - Get post by slug
- `PUT /api/posts/{id}` - Update a post
- `DELETE /api/posts/{id}` - Delete a post
- `POST /api/posts/{id}/publish` - Publish a post
- `POST /api/posts/{id}/unpublish` - Unpublish a post

### Comments
- `GET /api/comments/post/{post_id}` - Get comments for a post
- `POST /api/comments` - Create a comment
- `DELETE /api/comments/{id}` - Delete a comment

### Users
- `GET /api/users/{id}` - Get user by ID
- `GET /api/users/username/{username}` - Get user by username
- `POST /api/users` - Create a user
- `PUT /api/users/{id}` - Update a user
- `DELETE /api/users/{id}` - Delete a user

## Pages

- `/` - Home page with blog post listing
- `/posts/{slug}` - Individual post page with comments
- `/admin` - Admin dashboard for managing posts

## Features

- Create, read, update, and delete blog posts
- Publish/unpublish posts
- Comment system for published posts
- User management
- Responsive design with Tailwind CSS
- Full API documentation with Swagger UI

## Development

### Running Tests

Backend tests:
```bash
cd backend
pytest
```

### Code Quality

The project follows DDD principles:
- **Separation of Concerns**: Each layer has a specific responsibility
- **Dependency Rule**: Dependencies point inward (Infrastructure → Application → Domain)
- **Ubiquitous Language**: Domain terms used consistently
- **Aggregates**: Post is the aggregate root with Comments

## License

MIT
