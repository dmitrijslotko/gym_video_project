# Design: User Login

## Architecture Overview

A `/auth/login` endpoint accepts credentials, validates them against the user store, and returns JWT tokens. A `/auth/refresh` endpoint issues new access tokens from valid refresh tokens.

## Component Design

### Component 1: AuthRouter

**Responsibility**: HTTP layer — request validation, response formatting
**Location**: `src/api/auth_router.py`

### Component 2: AuthService

**Responsibility**: Business logic — credential verification, token generation
**Location**: `src/services/auth_service.py`

### Component 3: UserRepository

**Responsibility**: Data access — user lookup by email
**Location**: `src/models/user_repository.py`

## Data Flow

```mermaid
sequenceDiagram
    participant Client
    participant AuthRouter
    participant AuthService
    participant UserRepository
    participant Database
    Client->>AuthRouter: POST /auth/login {email, password}
    AuthRouter->>AuthService: authenticate(email, password)
    AuthService->>UserRepository: find_by_email(email)
    UserRepository->>Database: SELECT * FROM users WHERE email = ?
    Database-->>UserRepository: User row
    UserRepository-->>AuthService: User object
    AuthService->>AuthService: verify password hash
    AuthService-->>AuthRouter: TokenPair(access, refresh)
    AuthRouter-->>Client: 200 {data: {access_token, refresh_token}}
```

## Interfaces

```python
from pydantic import BaseModel, EmailStr

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenPair(BaseModel):
    access_token: str
    refresh_token: str

class RefreshRequest(BaseModel):
    refresh_token: str
```

## Database Changes

Assumes a `users` table already exists with columns: `id`, `email`, `password_hash`, `created_at`.

No new tables needed. Add index on `email` if not present.

## API Endpoints

| Method | Path          | Description                             |
| ------ | ------------- | --------------------------------------- |
| POST   | /auth/login   | Authenticate with email + password      |
| POST   | /auth/refresh | Get new access token from refresh token |

## Implementation Considerations

- Return identical error messages for wrong-email and wrong-password to prevent user enumeration
- Store refresh tokens server-side or use signed JWTs with a separate secret
- Rate limiting should be applied at the router/middleware level
