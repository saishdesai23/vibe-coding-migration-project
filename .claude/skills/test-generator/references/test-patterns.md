# Test Patterns — TypeScript / React / Vitest

Code patterns and helpers to use when generating tests.
Read this file before writing any test code.

---

## Test Infrastructure Files

Create these shared helpers in `tests/helpers/` before generating any Category 4+ tests.

### `tests/helpers/renderWithProviders.tsx`

Wraps components in the full provider stack for integration testing.

```tsx
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { MemoryRouter, type MemoryRouterProps } from 'react-router-dom';
import { render, type RenderOptions } from '@testing-library/react';
import { AuthProvider } from '@/features/auth/store/authContext';
import { ToastProvider } from '@/components/toast/Toast';
import type { ReactNode } from 'react';

interface ProvidersProps {
  children: ReactNode;
}

function createTestQueryClient() {
  return new QueryClient({
    defaultOptions: {
      queries: { retry: false, gcTime: 0 },
      mutations: { retry: false },
    },
  });
}

export function renderWithProviders(
  ui: ReactNode,
  options?: {
    renderOptions?: Omit<RenderOptions, 'wrapper'>;
    routerProps?: MemoryRouterProps;
  }
) {
  const queryClient = createTestQueryClient();

  function Wrapper({ children }: ProvidersProps) {
    return (
      <QueryClientProvider client={queryClient}>
        <AuthProvider>
          <ToastProvider>
            <MemoryRouter {...options?.routerProps}>
              {children}
            </MemoryRouter>
          </ToastProvider>
        </AuthProvider>
      </QueryClientProvider>
    );
  }

  return {
    ...render(ui, { wrapper: Wrapper, ...options?.renderOptions }),
    queryClient,
  };
}
```

### `tests/helpers/mockApi.ts`

Typed mock factories for all API modules.

```ts
import { vi } from 'vitest';
import type { PaginatedResponse } from '@/types/common';

export function createMockFetch(response: unknown, ok = true, status = 200) {
  return vi.fn().mockResolvedValue({
    ok,
    status,
    json: () => Promise.resolve(response),
  });
}

export function createPaginatedResponse<T>(data: T[]): PaginatedResponse<T> {
  return {
    data,
    total: data.length,
    page: 1,
    pageSize: 20,
    totalPages: 1,
  };
}
```

### `tests/helpers/factories.ts`

Factory functions for creating typed test data.

```ts
import { CurrencyCode, UserRole } from '@/types/common';
import type { Inventory, Supplier, User, MyCompany } from '@/types/common';

let nextId = 1;

export function createMockInventory(overrides?: Partial<Inventory>): Inventory {
  const id = nextId++;
  return {
    id,
    code: `ITEM-${id}`,
    productName: `Product ${id}`,
    supplierId: 'SLite_TestCo',
    quantity: 100,
    unitPrice: 999,
    unitTax: 60,
    createdAt: '2026-01-01T00:00:00Z',
    updatedAt: '2026-01-01T00:00:00Z',
    deletedAt: null,
    ...overrides,
  };
}

export function createMockSupplier(overrides?: Partial<Supplier>): Supplier {
  const id = nextId++;
  return {
    id,
    companyId: `SLite_Supplier${id}`,
    registration: `REG-${id}`,
    companyName: `Supplier ${id}`,
    companyAddress: `${id} Test Street`,
    companyTelephone: `555-${String(id).padStart(4, '0')}`,
    cashFlow: 50000,
    createdAt: '2026-01-01T00:00:00Z',
    updatedAt: '2026-01-01T00:00:00Z',
    deletedAt: null,
    ...overrides,
  };
}

export function createMockUser(overrides?: Partial<User>): User {
  const id = nextId++;
  return {
    id,
    username: `user${id}`,
    name: `Test User ${id}`,
    passwordHash: '$2b$12$hashedvalue',
    role: UserRole.STAFF,
    createdAt: '2026-01-01T00:00:00Z',
    updatedAt: '2026-01-01T00:00:00Z',
    deletedAt: null,
    ...overrides,
  };
}

export function createMockCompany(overrides?: Partial<MyCompany>): MyCompany {
  return {
    id: 1,
    companyId: 'SLite_TestCo',
    companyName: 'TestCo International',
    companyRegistration: 'REG-001',
    companyAddress: '123 Business Street',
    companyTelephone: '555-0100',
    tax: 6,
    currency: CurrencyCode.MYR,
    createdAt: '2026-01-01T00:00:00Z',
    updatedAt: '2026-01-01T00:00:00Z',
    ...overrides,
  };
}
```

---

## Test Patterns by Category

### Pattern: Pure Function Tests (Category 1)

```ts
import { describe, it, expect } from 'vitest';
import { targetFunction } from '@/path/to/module';

describe('targetFunction', () => {
  it('should handle normal input', () => {
    expect(targetFunction('input')).toBe('expected');
  });

  it('should handle edge case', () => {
    expect(targetFunction('')).toBe('fallback');
  });
});
```

### Pattern: Hook Tests with Fake Timers (Category 2)

```ts
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { renderHook, act } from '@testing-library/react';
import { useTargetHook } from '@/hooks/useTargetHook';

describe('useTargetHook', () => {
  beforeEach(() => vi.useFakeTimers());
  afterEach(() => vi.useRealTimers());

  it('should update after delay', () => {
    const { result } = renderHook(() => useTargetHook('value', 300));
    act(() => { vi.advanceTimersByTime(300); });
    expect(result.current).toBe('value');
  });
});
```

### Pattern: Auth Context Tests (Category 3)

```ts
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { renderHook, act, waitFor } from '@testing-library/react';
import { AuthProvider, useAuth } from '@/features/auth/store/authContext';
import { authApi } from '@/features/auth/api/authApi';
import type { ReactNode } from 'react';

vi.mock('@/features/auth/api/authApi');
const mockedAuthApi = vi.mocked(authApi);

function wrapper({ children }: { children: ReactNode }) {
  return <AuthProvider>{children}</AuthProvider>;
}

describe('useAuth', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    mockedAuthApi.me.mockRejectedValue(new Error('No session'));
  });

  it('should login successfully', async () => {
    mockedAuthApi.login.mockResolvedValue({
      user: { id: 1, username: 'admin', name: 'Admin', role: 'ADMIN' },
      token: 'jwt',
    });

    const { result } = renderHook(() => useAuth(), { wrapper });
    await waitFor(() => expect(result.current.isLoading).toBe(false));

    await act(async () => {
      await result.current.login('admin', 'password');
    });

    expect(result.current.isAuthenticated).toBe(true);
    expect(result.current.user?.username).toBe('admin');
  });
});
```

### Pattern: Component Tests (Category 4, 5)

```ts
import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { TargetComponent } from './TargetComponent';

describe('TargetComponent', () => {
  it('should render content', () => {
    render(<TargetComponent prop="value" />);
    expect(screen.getByText('expected text')).toBeInTheDocument();
  });

  it('should call callback on click', async () => {
    const user = userEvent.setup();
    const onClick = vi.fn();
    render(<TargetComponent onClick={onClick} />);
    await user.click(screen.getByRole('button', { name: 'Action' }));
    expect(onClick).toHaveBeenCalledOnce();
  });
});
```

### Pattern: Guard Component Tests (Category 6)

```ts
import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { MemoryRouter, Route, Routes } from 'react-router-dom';
import { ProtectedRoute } from '@/components/auth/ProtectedRoute';

// Mock the useAuth hook
vi.mock('@/features/auth/hooks/useAuth', () => ({
  useAuth: vi.fn(),
}));

import { useAuth } from '@/features/auth/hooks/useAuth';
const mockedUseAuth = vi.mocked(useAuth);

describe('ProtectedRoute', () => {
  it('should render outlet when authenticated', () => {
    mockedUseAuth.mockReturnValue({
      user: { id: 1, username: 'admin', name: 'Admin', role: 'ADMIN' as const },
      isAuthenticated: true,
      isLoading: false,
      login: vi.fn(),
      logout: vi.fn(),
    });

    render(
      <MemoryRouter initialEntries={['/protected']}>
        <Routes>
          <Route element={<ProtectedRoute />}>
            <Route path="/protected" element={<div>Protected Content</div>} />
          </Route>
          <Route path="/login" element={<div>Login Page</div>} />
        </Routes>
      </MemoryRouter>
    );

    expect(screen.getByText('Protected Content')).toBeInTheDocument();
  });
});
```

### Pattern: Feature Hook Tests with QueryClient (Category 7)

```ts
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { renderHook, waitFor } from '@testing-library/react';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { useInventoryList } from '@/features/inventory/hooks/useInventoryList';
import { inventoryApi } from '@/features/inventory/api/inventoryApi';
import { createPaginatedResponse } from '../../helpers/mockApi';
import { createMockInventory } from '../../helpers/factories';
import type { ReactNode } from 'react';

vi.mock('@/features/inventory/api/inventoryApi');
const mockedApi = vi.mocked(inventoryApi);

function createWrapper() {
  const queryClient = new QueryClient({
    defaultOptions: { queries: { retry: false } },
  });
  return ({ children }: { children: ReactNode }) => (
    <QueryClientProvider client={queryClient}>{children}</QueryClientProvider>
  );
}

describe('useInventoryList', () => {
  beforeEach(() => vi.clearAllMocks());

  it('should fetch inventory list', async () => {
    const items = [createMockInventory(), createMockInventory()];
    mockedApi.list.mockResolvedValue(createPaginatedResponse(items));

    const { result } = renderHook(() => useInventoryList(), {
      wrapper: createWrapper(),
    });

    await waitFor(() => expect(result.current.isSuccess).toBe(true));
    expect(result.current.data?.data).toHaveLength(2);
    expect(mockedApi.list).toHaveBeenCalledOnce();
  });
});
```

### Pattern: API Service Tests with Mocked Fetch (Category 9)

```ts
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { createMockFetch } from '../../helpers/mockApi';

// Must mock import.meta.env before importing the module
vi.stubEnv('VITE_API_BASE_URL', 'http://test-api');

// Import after env stub
const { apiClient } = await import('@/services/apiClient');

describe('apiClient', () => {
  beforeEach(() => vi.restoreAllMocks());

  it('should return parsed JSON on success', async () => {
    global.fetch = createMockFetch({ data: 'test' });
    const result = await apiClient('/endpoint');
    expect(result).toEqual({ data: 'test' });
    expect(fetch).toHaveBeenCalledWith(
      'http://test-api/endpoint',
      expect.objectContaining({ credentials: 'include' })
    );
  });

  it('should throw ApiError on failure', async () => {
    global.fetch = createMockFetch(
      { message: 'Not found', code: 'NOT_FOUND' },
      false,
      404
    );
    await expect(apiClient('/missing')).rejects.toEqual({
      message: 'Not found',
      code: 'NOT_FOUND',
    });
  });
});
```

### Pattern: Integration Tests with Full Providers (Category 8)

```ts
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { renderWithProviders } from '../../helpers/renderWithProviders';
import { InventoryListPage } from '@/features/inventory/components/InventoryListPage';
import { inventoryApi } from '@/features/inventory/api/inventoryApi';
import { createPaginatedResponse } from '../../helpers/mockApi';
import { createMockInventory } from '../../helpers/factories';

vi.mock('@/features/inventory/api/inventoryApi');
vi.mock('@/features/auth/api/authApi');
const mockedApi = vi.mocked(inventoryApi);

describe('InventoryListPage', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    const items = [createMockInventory({ code: 'WIDGET-01', productName: 'Widget' })];
    mockedApi.list.mockResolvedValue(createPaginatedResponse(items));
  });

  it('should render inventory list', async () => {
    renderWithProviders(<InventoryListPage />);
    await waitFor(() => {
      expect(screen.getByText('Widget')).toBeInTheDocument();
    });
  });
});
```

---

## Naming Conventions

| Element | Convention | Example |
|---|---|---|
| Test file (co-located) | `<Component>.test.tsx` | `DataTable.test.tsx` |
| Test file (tests/) | `<module>.test.ts` | `idGenerator.test.ts` |
| Integration test | `<PageName>.test.tsx` | `InventoryListPage.test.tsx` |
| Describe block | Component/function name | `describe('DataTable', () => {})` |
| Test case | `should <expected behaviour>` | `it('should render 5 rows', () => {})` |
| DD test ID comment | `// DD Test: <ID>` | `// DD Test: UT-06` |

---

## Vitest Configuration Notes

- `globals: true` is set — no need to import `describe`/`it`/`expect` (but explicit imports are preferred for clarity)
- `environment: 'jsdom'` is set — DOM APIs available
- `setupFiles: ['./tests/setup.ts']` loads `@testing-library/jest-dom/vitest`
- Path aliases `@/*` → `src/*` are configured in `vitest.config.ts`
