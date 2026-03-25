# ASD Section Extraction Guide

This guide maps each section of the Architecture Standards Document template to the types of content that should populate it, where to look in the reference links, and how to fall back when web content is insufficient.

---

## How to Use This Guide

For each section below:
1. **Primary source** — the page(s) or URL patterns most likely to contain the relevant content
2. **What to extract** — the specific concepts, rules, or patterns to look for
3. **Fallback** — what to write from general knowledge if the page doesn't yield enough detail

---

## Language / Framework Identification

Before populating any section, identify the target technology from the **first line** of `Reference_Links.md`. The first line declares the technology in `language/framework` format (e.g., `TypeScript/React`, `Python/Django`, `Java/Spring`). Parse this line to extract the **language** and **framework**, and use the framework as `[Technology]`.

The URL-based table below serves only as a **cross-check or fallback** if the first line is absent:

| Signal | Inferred Technology |
|---|---|
| `react.dev` | React (JavaScript/TypeScript UI library) |
| `vuejs.org` | Vue.js |
| `angular.io` | Angular |
| `docs.python.org` | Python |
| `go.dev/doc` | Go |
| `kotlinlang.org` | Kotlin / Android |
| `developer.apple.com/swift` | Swift / iOS |
| `fastapi.tiangolo.com` | Python / FastAPI |
| `nodejs.org/docs` | Node.js |
| `docs.djangoproject.com` | Python / Django |

Once identified, set the document title and all technology-specific references accordingly (e.g., "React Architecture Standards Document").

---

## Section-by-Section Extraction Map

### Document Header & Metadata
- **What to fill**: Document version, status, owner, audience, date
- **Source**: Not found in reference links — leave as template placeholders `[x.x]`, `[Month YYYY]`, etc.

---

### Section 1 — Core Design Principles

**React-specific mapping:**

| Principle | React Source URL | Key Concepts |
|---|---|---|
| Declarative Over Imperative | `/reference/react` (overview) | React's declarative UI model; describe what to render, not how |
| Component-Based Architecture | `/reference/react/components` | Built-in components; custom components as composable units |
| Unidirectional Data Flow | `/reference/rules` | Props flow downward; events propagate upward |
| Purity / No Side Effects | `/reference/rules/components-and-hooks-must-be-pure` | Components and hooks must be pure; same input → same output |
| Separation of Concerns | `/reference/react/hooks` | Hooks separate stateful logic from render logic |
| React's Ownership Model | `/reference/rules/react-calls-components-and-hooks` | React (not user code) calls components/hooks; don't call them directly |
| Rules of Hooks | `/reference/rules/rules-of-hooks` | Call only at top level; call only from React functions |

**Extraction instructions**: Fetch each URL above and look for:
- Paragraphs describing React's design philosophy
- Callout boxes marked "Pitfall", "Note", "Deep Dive"
- Any explicit "rules" or "must/must not" language

---

### Section 2 — Project Structure & Organization

**Primary source**: `/reference/react` (overview), general React community conventions

**What to extract**:
- Any official guidance on file organization
- Component co-location recommendations
- Barrel file / index export patterns

**Fallback** (use if official docs don't specify):
- Feature-based folder structure (`/features/[name]/components`, `/features/[name]/hooks`, etc.)
- Co-locate tests with source files
- `src/shared/` for cross-feature utilities
- `src/components/` for design-system primitives

**React-specific additions**:
- `.jsx` / `.tsx` extensions for component files
- `PascalCase` for component filenames
- `camelCase` for hook files (e.g., `useAuth.ts`)

---

### Section 3 — Component & Module Standards

**Primary sources**:
- `/reference/react/components` — built-in components, composition patterns
- `/reference/rules/components-and-hooks-must-be-pure` — purity requirements
- `/reference/rules/react-calls-components-and-hooks` — calling conventions

**What to extract**:
- Rules about component purity (no side effects during render)
- Server vs. client component distinctions (if mentioned)
- Rules about when/how to call components (only JSX, not as functions)
- Hook composition patterns

**Key React rules to surface**:
- Components must be idempotent — same props → same JSX
- Do not mutate props or external variables during render
- Do not call components as plain functions (`<MyComponent />` not `MyComponent()`)
- Hooks must not be called inside components conditionally

---

### Section 4 — State Management Patterns

**Primary sources**:
- `/reference/react/hooks` — useState, useReducer, useContext, useSyncExternalStore
- `/reference/rules/components-and-hooks-must-be-pure` — side effect rules

**What to extract**:
- `useState` for local, simple state
- `useReducer` for complex state with transitions
- `useContext` for shared/cross-tree state
- `useSyncExternalStore` for external store subscription
- Rules about state updates during render being forbidden
- Lazy initializers for expensive initial state

**State hierarchy mapping** (React-specific):
| Level | React Primitive |
|---|---|
| Local state | `useState`, `useReducer` |
| Shared local state | Lift state + props |
| Context/Scope | `useContext` + `createContext` |
| Application store | `useSyncExternalStore` (Zustand, Redux) |
| Server/remote state | `useEffect` + data-fetching library (TanStack Query) |
| URL state | `useSearchParams` (React Router) |

---

### Section 5 — Data Access & API Patterns

**Primary source**: `/reference/react/hooks` — `useEffect`, `use` hook

**What to extract**:
- `useEffect` for side effects / data fetching
- Cleanup functions in effects
- `use` hook for reading promises/context
- Suspense integration for async data

**Fallback guidance**:
- Centralize all `fetch`/`axios` calls in a dedicated `/services` or `/api` layer
- Never call APIs directly from JSX render
- Use TanStack Query or SWR for remote state management
- Always handle `loading`, `error`, and `success` states explicitly

---

### Section 6 — Routing & Navigation

**Primary source**: Not covered in the provided React reference links

**Fallback** (use fully):
- React Router v6 is the standard routing library for React SPAs
- Next.js App Router / Pages Router for framework-based routing
- Define all routes in a central `router.tsx` or `routes.ts`
- Use `<Navigate>` for guards; wrap protected routes in auth-checking components
- Use `kebab-case` URL paths
- Use `useNavigate` hook for programmatic navigation (not `window.location`)

---

### Section 7 — Security Standards

**Primary source**: `/reference/rules/components-and-hooks-must-be-pure` (side effects), general React docs

**What to extract**:
- Warnings about side effects during render
- Any XSS-related guidance (dangerouslySetInnerHTML warnings)

**Fallback**:
- Never use `dangerouslySetInnerHTML` with unsanitized user input
- Sanitize all user-generated content before rendering
- Store auth tokens in `httpOnly` cookies, not `localStorage`
- Validate input on both client (UX) and server (security)
- Never expose API keys in client-side bundle

---

### Section 8 — Accessibility Standards

**Primary source**: `/reference/react/components` — `<dialog>`, `<form>`, ARIA references

**What to extract**:
- Any built-in accessible component guidance
- ARIA attribute recommendations
- Keyboard interaction patterns

**Fallback**:
- WCAG 2.1 AA minimum compliance
- Use semantic HTML elements over `<div>`/`<span>` with ARIA
- Every interactive element must be keyboard focusable
- Images require `alt` text; decorative images use `alt=""`
- Use `aria-live` for dynamic content updates
- Test with `axe-core` in CI; zero critical violations

---

### Section 9 — Performance Standards

**Primary sources**:
- `/reference/react/hooks` — `useMemo`, `useCallback`, `useTransition`, `useDeferredValue`
- `/reference/react/components` — `<Suspense>`, `<lazy>`

**What to extract**:
- `useMemo` / `useCallback` — memoization patterns, when to use
- `useTransition` — marking non-urgent state updates
- `useDeferredValue` — deferring expensive re-renders
- `<Suspense>` — code splitting and lazy loading
- `React.lazy()` — dynamic import pattern

**Performance metrics** (from baseline template, keep as-is):
- LCP < 2.5s, INP < 200ms, CLS < 0.1
- Initial JS bundle < 200 KB compressed

---

### Section 10 — Testing Standards

**Primary source**: `/reference/rules/components-and-hooks-must-be-pure` — purity enables unit testing

**What to extract**:
- Purity as the foundation for unit testability
- Isolation of side effects as a testing enabler

**Fallback**:
- Use React Testing Library (RTL) for component tests — test behavior, not implementation
- Use Vitest or Jest as the test runner
- Use `renderHook` for testing custom hooks in isolation
- Mock external modules (API calls, timers) at the test boundary
- E2E: Playwright or Cypress for critical user journeys

---

### Section 11 — CI/CD & Code Quality Standards

**Primary source**: Not covered in reference links

**Fallback**:
- ESLint with `eslint-plugin-react`, `eslint-plugin-react-hooks`
- `eslint-plugin-react-hooks` enforces Rules of Hooks automatically
- TypeScript strict mode (`"strict": true`) required
- Prettier for formatting
- Husky + lint-staged for pre-commit hooks
- CI pipeline: `lint → typecheck → test → build → E2E`

---

### Section 12 — Error Handling & Observability

**Primary sources**:
- `/reference/react/components` — `<ErrorBoundary>` pattern (class component)
- `/reference/react/hooks` — error state in async hooks

**What to extract**:
- Error boundary component pattern
- When errors propagate vs. are caught by boundaries
- `useEffect` error handling patterns

**Fallback**:
- Every async operation models `idle | loading | success | error`
- Use Error Boundaries to catch render-time errors
- Log errors to an observability platform (Sentry, Datadog)
- Never surface raw stack traces to end users

---

### Section 13 — Architecture Decision Records (ADRs)

- **Source**: Not in reference links — keep baseline template text as-is
- Document significant decisions (e.g., "Why we use Zustand over Redux", "Why we use React Router over TanStack Router")

---

### Section 14 — Technology Addendum Framework

- **Source**: Not in reference links — keep baseline template text as-is
- Update the "Example Addenda" list to reflect the current technology stack

---

## Content Extraction Workflow

```
1. IDENTIFY technology from first line of Reference_Links.md (language/framework format)
2. FETCH each reference URL with web_fetch
3. FOR EACH section:
   a. Check this guide for the relevant URL(s)
   b. Scan fetched content for matching concepts
   c. Extract rules, patterns, and official guidance
   d. If content is sparse → apply fallback knowledge from this guide
4. WRITE the ASD using assets/ASD_Template.md structure
5. REPLACE all [placeholder] fields with technology-specific content
6. PRESERVE all baseline principles; add technology layer on top
```

---

## Quality Checklist

Before outputting the final ASD, verify:

- [ ] Document header updated with technology name (e.g., "React Architecture Standards Document")
- [ ] All `[placeholder]` tokens replaced or explicitly noted as "to be filled by team"
- [ ] Section 1 principles grounded in official documentation where possible
- [ ] Section 3 reflects actual component model of the technology
- [ ] Section 4 references the technology's actual state primitives
- [ ] Section 9 references the technology's actual performance optimization APIs
- [ ] Section 10 references the technology's actual testing toolchain
- [ ] No section left entirely empty — fallback knowledge applied where official docs are silent
- [ ] Glossary updated with technology-specific terms
- [ ] Appendix A quick-reference reflects technology-specific rules
