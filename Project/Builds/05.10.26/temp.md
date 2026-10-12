
Пользователи и управление курсами
erDiagram
    USERS {
        bigint id PK
        varchar email UK
        varchar password_hash
        varchar display_name
        boolean is_system_admin
        boolean can_create_courses
        boolean is_active
        datetime created_at
        datetime updated_at
    }

    COURSES {
        bigint id PK
        bigint created_by FK
        varchar title
        text description
        varchar status
        datetime created_at
        datetime updated_at
        datetime published_at
    }

    COURSE_TAGS {
        bigint id PK
        varchar name UK
    }

    COURSE_TAG_LINKS {
        bigint course_id PK, FK
        bigint tag_id PK, FK
    }

    USERS ||--o{ COURSES : creates
    COURSES ||--o{ COURSE_TAG_LINKS : has
    COURSE_TAGS ||--o{ COURSE_TAG_LINKS : categorizes

Участники курса и приглашения
erDiagram
    USERS {
        bigint id PK
        varchar email UK
    }

    COURSES {
        bigint id PK
        bigint created_by FK
    }

    COURSE_MEMBERSHIPS {
        bigint id PK
        bigint course_id FK
        bigint user_id FK
        varchar role
        datetime joined_at
    }

    COURSE_INVITATIONS {
        bigint id PK
        bigint course_id FK
        bigint created_by FK
        varchar token_hash UK
        varchar status
        datetime expires_at
        datetime created_at
    }

    INVITATION_ACCEPTANCES {
        bigint invitation_id PK, FK
        bigint user_id PK, FK
        datetime accepted_at
    }

    USERS ||--o{ COURSE_MEMBERSHIPS : participates
    COURSES ||--o{ COURSE_MEMBERSHIPS : has_members
    COURSES ||--o{ COURSE_INVITATIONS : has_invitations
    USERS ||--o{ COURSE_INVITATIONS : creates
    COURSE_INVITATIONS ||--o{ INVITATION_ACCEPTANCES : records
    USERS ||--o{ INVITATION_ACCEPTANCES : accepts

Учебные материалы, учебные работы и ответы
erDiagram
    COURSES {
        bigint id PK
    }

    USERS {
        bigint id PK
    }

    COURSE_MATERIALS {
        bigint id PK
        bigint course_id FK
        bigint author_id FK
        varchar title
        text content
        datetime created_at
        datetime updated_at
    }

    ASSIGNMENTS {
        bigint id PK
        bigint course_id FK
        bigint author_id FK
        varchar title
        text description
        datetime deadline
        datetime created_at
        datetime updated_at
    }

    SUBMISSIONS {
        bigint id PK
        bigint assignment_id FK
        bigint student_id FK
        text answer
        datetime submitted_at
        decimal grade
        text feedback
        bigint graded_by FK
        datetime graded_at
    }

    COURSES ||--o{ COURSE_MATERIALS : contains
    USERS ||--o{ COURSE_MATERIALS : authors
    COURSES ||--o{ ASSIGNMENTS : contains
    USERS ||--o{ ASSIGNMENTS : creates
    ASSIGNMENTS ||--o{ SUBMISSIONS : receives
    USERS ||--o{ SUBMISSIONS : submits
    USERS o|--o{ SUBMISSIONS : grades

Чат, опросы и предложения по улучшению курса
erDiagram
    COURSES {
        bigint id PK
    }

    USERS {
        bigint id PK
    }

    COURSE_MESSAGES {
        bigint id PK
        bigint course_id FK
        bigint author_id FK
        text content
        datetime created_at
        datetime deleted_at
        bigint moderated_by FK
    }

    COURSE_SURVEYS {
        bigint id PK
        bigint course_id FK
        bigint author_id FK
        varchar title
        datetime created_at
        datetime closes_at
    }

    SURVEY_OPTIONS {
        bigint id PK
        bigint survey_id FK
        varchar option_text
    }

    SURVEY_VOTES {
        bigint id PK
        bigint option_id FK
        bigint user_id FK
        datetime created_at
    }

    COURSE_IDEAS {
        bigint id PK
        bigint course_id FK
        bigint author_id FK
        varchar title
        text description
        varchar status
        datetime created_at
    }

    COURSES ||--o{ COURSE_MESSAGES : contains
    USERS ||--o{ COURSE_MESSAGES : writes
    USERS o|--o{ COURSE_MESSAGES : moderates
    COURSES ||--o{ COURSE_SURVEYS : contains
    USERS ||--o{ COURSE_SURVEYS : creates
    COURSE_SURVEYS ||--|{ SURVEY_OPTIONS : offers
    SURVEY_OPTIONS ||--o{ SURVEY_VOTES : receives
    USERS ||--o{ SURVEY_VOTES : casts
    COURSES ||--o{ COURSE_IDEAS : contains
    USERS ||--o{ COURSE_IDEAS : proposes

Авторизация, восстановление доступа и аудит разрешений
erDiagram
    USERS {
        bigint id PK
        varchar email UK
        boolean can_create_courses
        boolean is_system_admin
    }

    USER_SESSIONS {
        bigint id PK
        bigint user_id FK
        varchar token_hash UK
        datetime expires_at
        datetime revoked_at
        datetime created_at
    }

    PASSWORD_RESET_TOKENS {
        bigint id PK
        bigint user_id FK
        varchar token_hash UK
        datetime expires_at
        datetime used_at
        datetime created_at
    }

    COURSE_PERMISSION_AUDIT {
        bigint id PK
        bigint target_user_id FK
        bigint changed_by FK
        boolean old_value
        boolean new_value
        datetime changed_at
    }

    USERS ||--o{ USER_SESSIONS : has
    USERS ||--o{ PASSWORD_RESET_TOKENS : requests
    USERS ||--o{ COURSE_PERMISSION_AUDIT : receives_changes
    USERS ||--o{ COURSE_PERMISSION_AUDIT : performs_changes
