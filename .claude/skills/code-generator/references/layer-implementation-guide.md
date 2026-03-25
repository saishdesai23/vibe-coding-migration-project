# Layer Implementation Guide

Maps every REDD/DD layer to concrete implementation patterns per language.
Read the relevant language section before implementing each layer.

---

## Table of Contents

1. [Layer 2 — Data Models](#layer-2--data-models)
2. [Layer 3 — Business Logic](#layer-3--business-logic)
3. [Layer 4 — API / UI / CLI Layer](#layer-4--api--ui--cli-layer)
4. [Layer 5 — Persistence / Repository](#layer-5--persistence--repository)
5. [Layer 6 — Auth & Security](#layer-6--auth--security)
6. [Layer 7 — Tests](#layer-7--tests)
7. [Language-Specific Notes](#language-specific-notes)

---

## Layer 2 — Data Models

### Python
- Place models in `src/models/` as dataclasses or Pydantic `BaseModel` subclasses.
- One file per entity: `user.py`, `order.py`, etc.
- Use SQLAlchemy `DeclarativeBase` if a relational DB is implied.
- Type annotations required on all fields.

```python
# src/models/user.py
from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class User:
    id: int
    username: str
    email: str
    created_at: datetime = field(default_factory=datetime.utcnow)
```

### TypeScript / Node
- Place models in `src/models/` as TypeScript interfaces and/or classes.
- Use Zod schemas if validation is implied by the DD.

```typescript
// src/models/user.ts
export interface User {
  id: number;
  username: string;
  email: string;
  createdAt: Date;
}
```

### Java
- Place entity classes in `src/main/java/<package>/model/`.
- Annotate with JPA `@Entity` if persistence is relational.

```java
// src/main/java/com/example/model/User.java
@Entity
public class User {
    @Id @GeneratedValue
    private Long id;
    private String username;
    private String email;
    private LocalDateTime createdAt;
    // getters/setters omitted
}
```

### Go
- Place structs in `internal/model/` or directly in the feature package.
- Use `json` struct tags.

```go
// internal/model/user.go
type User struct {
    ID        int       `json:"id"`
    Username  string    `json:"username"`
    Email     string    `json:"email"`
    CreatedAt time.Time `json:"created_at"`
}
```

### C#
- Place classes in `<Project>/Models/`.
- Use records for immutable entities.

```csharp
// Models/User.cs
public record User(int Id, string Username, string Email, DateTime CreatedAt);
```

### Rust
- Place structs in `src/models/`.
- Derive `Debug`, `Clone`, `serde::Serialize`, `serde::Deserialize`.

```rust
// src/models/user.rs
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct User {
    pub id: i64,
    pub username: String,
    pub email: String,
    pub created_at: chrono::DateTime<chrono::Utc>,
}
```

---

## Layer 3 — Business Logic

### Placement by Language

| Language | Folder |
|---|---|
| Python | `src/services/` |
| TypeScript | `src/services/` |
| Java | `src/main/java/<pkg>/service/` |
| Go | `internal/service/` |
| C# | `<Project>/Services/` |
| Rust | `src/services/` |

### Rules
- One service file per aggregate root / domain concept.
- Each function/method name must map to a DD operation or rule identifier.
- Add a comment citing the rule: `# RULE-03: email must be unique`
- State transitions: implement as explicit methods that check pre-conditions and update state field.
- Throw/return domain errors — not HTTP errors — at this layer.

```python
# src/services/user_service.py
# RULE-01: username must be 3-32 chars, alphanumeric only
def validate_username(username: str) -> None:
    if not re.match(r'^[a-zA-Z0-9]{3,32}$', username):
        raise ValueError("Invalid username format")
```

---

## Layer 4 — API / UI / CLI Layer

### REST API

| Language | Framework (default) | Router folder |
|---|---|---|
| Python | FastAPI | `src/routers/` |
| TypeScript | Express | `src/routes/` |
| Java | Spring Boot | `src/main/java/<pkg>/controller/` |
| Go | net/http or chi | `internal/handler/` |
| C# | ASP.NET Core | `Controllers/` |
| Rust | Axum | `src/handlers/` |

- One router/controller per DD Screen or resource group.
- Each `OP-xx` in the DD becomes one handler function.
- HTTP method inferred from operation verb: Get→GET, Create/Submit→POST, Update→PUT/PATCH, Delete→DELETE.
- Route paths derived from entity names: `/users`, `/orders/{id}`.

### CLI

Use the standard CLI library for the language:

| Language | Library |
|---|---|
| Python | `argparse` or `click` |
| TypeScript | `commander` |
| Go | `cobra` |
| Rust | `clap` |
| Java | `picocli` |
| C# | `System.CommandLine` |

One command per DD screen/operation.

---

## Layer 5 — Persistence / Repository

### Pattern
Use the Repository pattern: one repository class per entity with CRUD methods matching DD Layer 5 operations.

### Default Storage
If the DD does not specify a database, use an **in-memory map/dict** stub with a comment:
```python
# TODO(DD): Replace with real DB. DD Section 2 did not specify storage technology.
```

### Folder Placement

| Language | Folder |
|---|---|
| Python | `src/repositories/` |
| TypeScript | `src/repositories/` |
| Java | `src/main/java/<pkg>/repository/` |
| Go | `internal/repository/` |
| C# | `<Project>/Repositories/` |
| Rust | `src/repositories/` |

```python
# src/repositories/user_repository.py
class UserRepository:
    def __init__(self):
        self._store: dict[int, User] = {}  # TODO(DD): replace with DB

    def find_by_id(self, user_id: int) -> User | None:
        return self._store.get(user_id)

    def save(self, user: User) -> User:
        self._store[user.id] = user
        return user
```

---

## Layer 6 — Auth & Security

### Placement

| Language | Folder |
|---|---|
| Python | `src/auth/` |
| TypeScript | `src/middleware/` |
| Java | `src/main/java/<pkg>/security/` |
| Go | `internal/middleware/` |
| C# | `<Project>/Middleware/` |
| Rust | `src/middleware/` |

### Patterns
- **Role guard**: decorator/middleware that checks `current_user.role in allowed_roles`.
- **Session**: stub with a comment if the DD does not specify the session mechanism.
- **Secrets**: use environment variables; never hard-code. Add `.env.example` with placeholder keys.

```python
# src/auth/guards.py
def require_role(*roles: str):
    def decorator(func):
        def wrapper(request, *args, **kwargs):
            user = get_current_user(request)
            if user.role not in roles:
                raise PermissionError("Insufficient role")
            return func(request, *args, **kwargs)
        return wrapper
    return decorator
```

---

## Layer 7 — Tests (Deferred to Phase 3)

> **Test implementation is handled by the tester agent (Phase 3).** The code-generator
> creates only the test folder structure — no test code. This avoids generating stubs
> that Phase 3 would discard and replace with comprehensive tests.

### Test Folder Convention (create folder only)

| Language | Test folder to create |
|---|---|
| Python | `tests/` |
| TypeScript | `tests/` |
| Java | `src/test/java/<package>/` |
| Go | (no separate folder — tests sit alongside source) |
| C# | `<Project>.Tests/` |
| Rust | `tests/` |

Create the folder and add a single `README.md` placeholder:
```markdown
# Tests
Tests for this repository are generated by the tester agent (Phase 3 of the pipeline).
Run the test-generator skill to populate this directory.
```

---

## Language-Specific Notes

### Python
- Minimum Python 3.11.
- Use `pyproject.toml` (PEP 621) as the manifest.
- Virtual environment: note in README (`python -m venv .venv && source .venv/bin/activate`).
- Formatter: `black`; linter: `ruff` (add as dev dependencies).

### TypeScript / Node
- Minimum Node 20.
- `tsconfig.json` with `"strict": true`.
- Use `vitest` for tests unless DD specifies Jest.
- Build output to `dist/`.

### Java
- Minimum Java 17.
- Maven (`pom.xml`) unless DD specifies Gradle.
- Use `junit-jupiter` for tests.
- Spring Boot 3.x if web/REST is implied.

### Go
- Minimum Go 1.22.
- Module path: `github.com/<org>/<repo-name>` (use `example.com` if unknown).
- Use `testify/assert` for test assertions.

### C#
- Minimum .NET 8.
- Use `xunit` for tests.
- Top-level statements in `Program.cs`.

### Rust
- Edition 2021.
- Use `tokio` runtime if async is implied.
- Use `serde` + `serde_json` for serialisation.
