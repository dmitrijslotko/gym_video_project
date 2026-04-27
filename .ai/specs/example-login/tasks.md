# Tasks: User Login

## Implementation Plan

Tasks are ordered by dependency. Complete them in sequence.

### Phase 1: Foundation

- [x] **Task 1**: Create `LoginRequest`, `TokenPair`, and `RefreshRequest` Pydantic models
  - Files: `src/models/auth_schemas.py`
  - Tests: `src/models/test_auth_schemas.py`
  - Acceptance criteria: Req 1.1

- [x] **Task 2**: Create `UserRepository.find_by_email()` data access method
  - Files: `src/models/user_repository.py`
  - Tests: `src/models/test_user_repository.py`
  - Depends on: Task 1

### Phase 2: Core Logic

- [x] **Task 3**: Implement `AuthService.authenticate()` with password verification and JWT generation
  - Files: `src/services/auth_service.py`
  - Tests: `src/services/test_auth_service.py`
  - Depends on: Task 1, Task 2

- [x] **Task 4**: Implement `AuthService.refresh_token()` for token refresh flow
  - Files: `src/services/auth_service.py`
  - Tests: `src/services/test_auth_service.py`
  - Depends on: Task 3

### Phase 3: Integration

- [ ] **Task 5**: Create `POST /auth/login` and `POST /auth/refresh` endpoints
  - Files: `src/api/auth_router.py`
  - Tests: `src/api/test_auth_router.py`
  - Depends on: Task 3, Task 4

- [ ] **Task 6**: Add rate limiting middleware (5 req/min per IP)
  - Files: `src/api/middleware/rate_limiter.py`
  - Depends on: Task 5

### Phase 4: Polish

- [ ] **Task 7**: Documentation and cleanup
- [ ] **Task 8**: Final review checklist

## Changelog

_This is an example spec. Some tasks are marked complete to show the workflow in action._
