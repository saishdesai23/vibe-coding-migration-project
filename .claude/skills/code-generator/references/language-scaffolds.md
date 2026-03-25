# Language Scaffolds

Canonical project skeletons for each supported language.
Copy the directory layout and manifest content verbatim, then customise names.

---

## Python

### Directory Layout
```
<RepoName>/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── models/
│   │   └── __init__.py
│   ├── services/
│   │   └── __init__.py
│   ├── repositories/
│   │   └── __init__.py
│   ├── routers/          # if REST API
│   │   └── __init__.py
│   └── auth/
│       └── __init__.py
├── tests/
│   ├── __init__.py
│   └── conftest.py
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

### `pyproject.toml`
```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "<repo-name>"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = []

[project.optional-dependencies]
dev = ["pytest", "black", "ruff"]

[tool.pytest.ini_options]
testpaths = ["tests"]
```

### `.gitignore`
```
__pycache__/
*.pyc
.venv/
dist/
.env
```

---

## TypeScript / Node

### Directory Layout
```
<RepoName>/
├── src/
│   ├── index.ts
│   ├── models/
│   ├── services/
│   ├── repositories/
│   ├── routes/           # if REST API
│   └── middleware/
├── tests/
├── .env.example
├── .gitignore
├── package.json
├── tsconfig.json
└── README.md
```

### `package.json`
```json
{
  "name": "<repo-name>",
  "version": "0.1.0",
  "scripts": {
    "build": "tsc",
    "start": "node dist/index.js",
    "dev": "ts-node src/index.ts",
    "test": "vitest run"
  },
  "dependencies": {},
  "devDependencies": {
    "typescript": "^5.0.0",
    "ts-node": "^10.9.0",
    "vitest": "^1.0.0",
    "@types/node": "^20.0.0"
  }
}
```

### `tsconfig.json`
```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "commonjs",
    "outDir": "dist",
    "rootDir": "src",
    "strict": true,
    "esModuleInterop": true
  },
  "include": ["src"],
  "exclude": ["node_modules", "dist"]
}
```

### `.gitignore`
```
node_modules/
dist/
.env
```

---

## Java (Maven)

### Directory Layout
```
<RepoName>/
├── src/
│   ├── main/
│   │   └── java/com/example/<reponame>/
│   │       ├── Main.java
│   │       ├── model/
│   │       ├── service/
│   │       ├── repository/
│   │       ├── controller/    # if REST API
│   │       └── security/
│   └── test/
│       └── java/com/example/<reponame>/
├── .gitignore
├── pom.xml
└── README.md
```

### `pom.xml`
```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
  <modelVersion>4.0.0</modelVersion>
  <groupId>com.example</groupId>
  <artifactId><repo-name></artifactId>
  <version>0.1.0</version>
  <properties>
    <maven.compiler.source>17</maven.compiler.source>
    <maven.compiler.target>17</maven.compiler.target>
  </properties>
  <dependencies>
    <dependency>
      <groupId>org.junit.jupiter</groupId>
      <artifactId>junit-jupiter</artifactId>
      <version>5.10.0</version>
      <scope>test</scope>
    </dependency>
  </dependencies>
</project>
```

### `.gitignore`
```
target/
*.class
.env
```

---

## Go

### Directory Layout
```
<RepoName>/
├── cmd/
│   └── main.go
├── internal/
│   ├── model/
│   ├── service/
│   ├── repository/
│   ├── handler/          # if REST API
│   └── middleware/
├── .env.example
├── .gitignore
├── go.mod
└── README.md
```

### `go.mod`
```
module example.com/<repo-name>

go <version e.g. 1.22>
```

### `.gitignore`
```
*.exe
*.test
.env
/dist/
```

---

## C# (.NET)

### Directory Layout
```
<RepoName>/
├── <RepoName>/
│   ├── Program.cs
│   ├── Models/
│   ├── Services/
│   ├── Repositories/
│   ├── Controllers/      # if REST API
│   └── Middleware/
├── <RepoName>.Tests/
│   └── <RepoName>.Tests.csproj
├── <RepoName>.sln
├── .gitignore
└── README.md
```

### `<RepoName>.csproj`
```xml
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <OutputType>Exe</OutputType>
    <TargetFramework>net8.0</TargetFramework>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
  </PropertyGroup>
</Project>
```

### `.gitignore`
```
bin/
obj/
.env
*.user
```

---

## Rust

### Directory Layout
```
<RepoName>/
├── src/
│   ├── main.rs
│   ├── models/
│   │   └── mod.rs
│   ├── services/
│   │   └── mod.rs
│   ├── repositories/
│   │   └── mod.rs
│   └── handlers/         # if REST API
│       └── mod.rs
├── tests/
├── .env.example
├── .gitignore
├── Cargo.toml
└── README.md
```

### `Cargo.toml`
```toml
[package]
name = "<repo-name>"
version = "0.1.0"
edition = "2021"

[dependencies]
serde = { version = "1", features = ["derive"] }
serde_json = "1"

[dev-dependencies]
```

### `.gitignore`
```
/target
.env
```

---

## Ruby

### Directory Layout
```
<RepoName>/
├── lib/
│   ├── <repo_name>.rb
│   ├── models/
│   ├── services/
│   └── repositories/
├── spec/              # RSpec tests
│   └── spec_helper.rb
├── .env.example
├── .gitignore
├── Gemfile
└── README.md
```

### `Gemfile`
```ruby
source "https://rubygems.org"

ruby ">= 3.2"

gem "rspec", group: :test
```

### `.gitignore`
```
.bundle/
vendor/
.env
*.gem
```

---

## README Template

Use this template for every generated repo's `README.md`:

```markdown
# <RepoName>

> Generated from `DD_<RepoName>` on <date>.

## Overview

<One paragraph summarising the system purpose — taken from DD Section 1.>

## Prerequisites

<List language runtime, version, and any required tools.>

## Setup

```bash
# Clone
git clone <url>
cd <RepoName>

# Install dependencies
<language-specific install command>

# Configure environment
cp .env.example .env
# Edit .env with your values
```

## Running

```bash
<language-specific run command>
```

## Testing

```bash
<language-specific test command>
```

## Architecture

See `DD_<RepoName>.md` in this repository for the full design document.

## TODO

List any `TODO(DD):` items that require human resolution before production use.
```
