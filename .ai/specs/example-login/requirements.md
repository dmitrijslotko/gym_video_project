# Requirements: User Login

## Overview

Allow registered users to authenticate with email and password, receiving a JWT token for subsequent API requests.

## User Stories

### Story 1: Login with credentials

**As a** registered user
**I want** to log in with my email and password
**So that** I can access protected resources

#### Acceptance Criteria

- WHEN a user submits valid credentials THE SYSTEM SHALL return a JWT access token and a refresh token
- WHEN a user submits an invalid password THE SYSTEM SHALL return a 401 error with message "Invalid credentials"
- WHEN a user submits a non-existent email THE SYSTEM SHALL return a 401 error with message "Invalid credentials" (no user enumeration)

### Story 2: Token refresh

**As a** logged-in user
**I want** to refresh my expired access token
**So that** I stay authenticated without re-entering credentials

#### Acceptance Criteria

- WHEN a user submits a valid refresh token THE SYSTEM SHALL return a new access token
- WHEN a user submits an expired or invalid refresh token THE SYSTEM SHALL return a 401 error

## Non-Functional Requirements

- THE SYSTEM SHALL hash passwords using bcrypt with a cost factor of at least 12
- THE SYSTEM SHALL rate-limit login attempts to 5 per minute per IP

## Out of Scope

- Social/OAuth login
- Multi-factor authentication
- Password reset flow
