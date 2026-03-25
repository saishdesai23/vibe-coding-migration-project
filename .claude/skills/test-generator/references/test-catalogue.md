# Test Catalogue — Per-Category Test Case Guide

Use this catalogue during Step 3 (Generate Tests) of the test-generator skill.
For each category, generate the listed test cases in the specified test file location.

---

## How to Use

1. Work through categories in order (1 → 9) — dependencies flow downward.
2. For each test ID, create the exact test cases described.
3. After completing each category, run tests to verify before moving to the next.
4. Mark each test ID as Created / Skipped (with reason) in the report.

---

## Category 1 — Pure Functions (Unit)

**Test location:** `tests/unit/` (co-located by source module)
**Dependencies:** None — these tests have no mocks, no React, no providers.
**Run command:** `npx vitest run tests/unit/`

| Test ID | Target | Source File | Test File | Test Cases |
|---|---|---|---|---|
| U-01 | `generateCompanyId` | `src/utils/idGenerator.ts` | `tests/unit/idGenerator.test.ts` | (1) Single word → `SLite_Word`, (2) Multi-word → first word only, (3) Empty string → `SLite_`, (4) Whitespace-only → `SLite_`, (5) Leading/trailing spaces trimmed |
| U-02 | `generateItemId` | `src/utils/idGenerator.ts` | `tests/unit/idGenerator.test.ts` | (1) Normal → `Supplier_Item`, (2) Empty supplier → `_Item`, (3) Empty item → `Supplier_`, (4) Both empty → `_` |
| U-03 | `formatCurrency` | `src/utils/formatters.ts` | `tests/unit/formatters.test.ts` | (1) Normal cents → formatted, (2) Zero → `XX 0.00`, (3) Large number, (4) Custom currency code |
| U-04 | `formatDate` | `src/utils/formatters.ts` | `tests/unit/formatters.test.ts` | (1) Valid ISO string returns formatted date, (2) Midnight edge case |
| U-05 | `hasRole` | `src/features/auth/utils.ts` | `tests/unit/hasRole.test.ts` | (1) Role in list → true, (2) Role not in list → false, (3) Undefined role → false, (4) Empty allowed list → false |
| U-06 | `inventorySchema` | `src/types/validation.ts` | `tests/unit/validation.test.ts` | (1) Valid passes, (2) Missing code fails, (3) Missing productName fails, (4) Missing supplierId fails, (5) Negative quantity fails with message, (6) Negative unitPrice fails, (7) Negative unitTax fails, (8) Coerces string numbers |
| U-07 | `supplierSchema` | `src/types/validation.ts` | `tests/unit/validation.test.ts` | (1) Valid passes, (2) Empty companyName fails with "required", (3) Empty registration fails, (4) Empty address fails, (5) Empty telephone fails, (6) Negative cashFlow fails |
| U-08 | `companySchema` | `src/types/validation.ts` | `tests/unit/validation.test.ts` | (1) Valid passes, (2) Tax = 0 passes, (3) Tax = 100 passes, (4) Tax > 100 fails with "between 0 and 100", (5) Tax < 0 fails, (6) Invalid currency enum fails |
| U-09 | `userSchema` | `src/types/validation.ts` | `tests/unit/validation.test.ts` | (1) Valid passes, (2) Password mismatch fails with "do not match", (3) Password < 8 chars fails, (4) Username < 3 chars fails, (5) Empty name fails, (6) Invalid role fails |
| U-10 | `loginSchema` | `src/types/validation.ts` | `tests/unit/validation.test.ts` | (1) Valid passes, (2) Empty username fails, (3) Empty password fails |
| U-11 | `searchSchema` | `src/types/validation.ts` | `tests/unit/validation.test.ts` | (1) Valid short string passes, (2) String > 200 chars fails |
| U-12 | Constants | `src/constants/index.ts` | `tests/unit/constants.test.ts` | (1) COMPANY_ID_PREFIX equals `SLite_`, (2) CURRENCY_OPTIONS has length 2 and contains MYR + USD, (3) SEARCH_DEBOUNCE_MS equals 300, (4) DEFAULT_PAGE_SIZE equals 20 |

---

## Category 2 — Shared Hooks (Unit)

**Test location:** `tests/unit/`
**Dependencies:** `renderHook` from `@testing-library/react`, `vi.useFakeTimers()`
**Run command:** `npx vitest run tests/unit/`

| Test ID | Target | Source File | Test File | Test Cases |
|---|---|---|---|---|
| U-20 | `useDebounce` | `src/hooks/useDebounce.ts` | `tests/unit/useDebounce.test.ts` | (1) Returns initial value immediately, (2) Updates after delay, (3) Rapid changes emit only final value, (4) Cleared value debounces to empty |
| U-21 | `useConfirmDialog` | `src/hooks/useConfirmDialog.ts` | `tests/unit/useConfirmDialog.test.ts` | (1) Initial state: isOpen=false, (2) openDialog sets isOpen=true + title + message, (3) closeDialog sets isOpen=false, (4) confirm calls onConfirm callback + closes, (5) Multiple opens/closes cycle correctly |
| U-22 | `useToast` | `src/components/toast/Toast.tsx` | `tests/unit/useToast.test.ts` | (1) success() adds success toast, (2) error() adds error toast, (3) info() adds info toast, (4) Toast auto-removes after 4000ms, (5) Throws when used outside ToastProvider |

---

## Category 3 — Auth Context (Unit)

**Test location:** `tests/unit/`
**Dependencies:** Mocked `authApi`, custom wrapper with `AuthProvider`
**Mock pattern:** `vi.mock('@/features/auth/api/authApi')`

| Test ID | Target | Source File | Test File | Test Cases |
|---|---|---|---|---|
| U-30 | `AuthProvider + useAuth` | `src/features/auth/store/authContext.tsx` | `tests/unit/authContext.test.ts` | (1) Successful login → user set, isAuthenticated=true, (2) Failed login → error thrown, user=null, isAuthenticated=false, (3) Logout → user cleared, isAuthenticated=false, (4) Session restore on mount — authApi.me() returns user → user populated, (5) Session expired on mount — authApi.me() throws → user=null, (6) useAuth outside AuthProvider → throws error |

---

## Category 4 — Shared Components (Unit)

**Test location:** Co-located: `src/components/<name>/<Name>.test.tsx`
**Dependencies:** `render`, `screen`, `userEvent` from `@testing-library/react`

| Test ID | Target | Source File | Test File | Test Cases |
|---|---|---|---|---|
| U-40 | `DataTable` | `src/components/data-table/DataTable.tsx` | `src/components/data-table/DataTable.test.tsx` | (1) Renders correct number of rows, (2) Renders column headers, (3) Empty data shows emptyMessage, (4) Custom emptyMessage displayed, (5) Action buttons render per row, (6) Action button click fires with correct item |
| U-41 | `FormField` | `src/components/form-field/FormField.tsx` | `src/components/form-field/FormField.test.tsx` | (1) Renders label text, (2) Renders children, (3) Shows error message when error prop set, (4) No error element when error undefined, (5) htmlFor links label to input |
| U-42 | `SearchInput` | `src/components/search-input/SearchInput.tsx` | `src/components/search-input/SearchInput.test.tsx` | (1) Renders input with placeholder, (2) onChange fires on typing, (3) Clear button visible when value non-empty, (4) Clear button hidden when value empty, (5) Clear button calls onChange with empty string |
| U-43 | `ConfirmDialog` | `src/components/confirm-dialog/ConfirmDialog.tsx` | `src/components/confirm-dialog/ConfirmDialog.test.tsx` | (1) Renders when open=true, (2) Not rendered when open=false, (3) Shows title and message, (4) Yes button calls onConfirm, (5) Cancel button calls onCancel |
| U-44 | `LoadingSpinner` | `src/components/loading-spinner/LoadingSpinner.tsx` | `src/components/loading-spinner/LoadingSpinner.test.tsx` | (1) Renders with role="status", (2) Contains "Loading..." text |
| U-45 | `ErrorFallback` | `src/components/error-boundary/ErrorFallback.tsx` | `src/components/error-boundary/ErrorFallback.test.tsx` | (1) Displays error message, (2) Retry button calls resetErrorBoundary, (3) No retry button when resetErrorBoundary undefined |
| U-46 | `AppErrorBoundary` | `src/components/error-boundary/AppErrorBoundary.tsx` | `src/components/error-boundary/AppErrorBoundary.test.tsx` | (1) Renders children when no error, (2) Shows ErrorFallback when child throws, (3) Logs error to console.error |
| U-47 | `Toast/ToastProvider` | `src/components/toast/Toast.tsx` | `src/components/toast/Toast.test.tsx` | (1) Toast appears on success(), (2) Toast appears on error(), (3) Toast disappears after 4000ms, (4) Close button removes toast immediately |

---

## Category 5 — Feature Form Components (Unit)

**Test location:** Co-located: `src/features/<feature>/components/<Form>.test.tsx`
**Dependencies:** `render`, `screen`, `userEvent`, mock callbacks

| Test ID | Target | Source File | Test File | Test Cases |
|---|---|---|---|---|
| U-50 | `LoginForm` | `src/features/auth/components/LoginForm.tsx` | `src/features/auth/components/LoginForm.test.tsx` | (1) Renders username and password fields, (2) Valid submit calls onSubmit with values, (3) Empty fields show validation errors, (4) Displays server error prop, (5) Button disabled when isSubmitting=true, (6) Button shows "Signing in..." when submitting |
| U-51 | `InventoryForm` | `src/features/inventory/components/InventoryForm.tsx` | `src/features/inventory/components/InventoryForm.test.tsx` | (1) Renders all 6 fields, (2) Supplier dropdown populated with supplier list, (3) onChange fires for each field, (4) onSupplierChange fires on dropdown change, (5) Submit calls onSubmit, (6) Code field read-only when not editing, (7) Button shows "Update Item" when isEdit=true |
| U-52 | `SupplierForm` | `src/features/supplier/components/SupplierForm.tsx` | `src/features/supplier/components/SupplierForm.test.tsx` | (1) Renders all 5 fields, (2) Shows generatedId text, (3) Submit calls onSubmit, (4) Button shows "Update Supplier" when isEdit=true |
| U-53 | `CompanyForm` | `src/features/company/components/CompanyForm.tsx` | `src/features/company/components/CompanyForm.test.tsx` | (1) Renders all 6 fields, (2) Currency dropdown has RM and USD options, (3) Shows generatedId, (4) Submit calls onSubmit, (5) Button shows "Update Company" when isEdit=true |
| U-54 | `UserForm` | `src/features/users/components/UserForm.tsx` | `src/features/users/components/UserForm.test.tsx` | (1) Renders all 5 fields, (2) Role dropdown has ADMIN/MANAGER/STAFF, (3) Username disabled when isEdit=true, (4) Submit calls onSubmit, (5) Password fields have autoComplete="new-password" |

---

## Category 6 — Auth Guards (Unit)

**Test location:** `tests/unit/`
**Dependencies:** `MemoryRouter`, mocked `useAuth`, `render`, `screen`

| Test ID | Target | Source File | Test File | Test Cases |
|---|---|---|---|---|
| U-60 | `ProtectedRoute` | `src/components/auth/ProtectedRoute.tsx` | `tests/unit/ProtectedRoute.test.tsx` | (1) Authenticated → renders Outlet content, (2) Unauthenticated → redirects to /login, (3) Loading → shows LoadingSpinner |
| U-61 | `RoleGuard` | `src/components/auth/RoleGuard.tsx` | `tests/unit/RoleGuard.test.tsx` | (1) User role in allowedRoles → renders Outlet, (2) User role NOT in allowedRoles → redirects to /, (3) No user → redirects to / |
| U-62 | `CompanySetupGuard` | `src/features/company/components/CompanySetupGuard.tsx` | `tests/unit/CompanySetupGuard.test.tsx` | (1) Company exists → renders Outlet, (2) No company → redirects to /company/setup, (3) Loading → shows LoadingSpinner |

---

## Category 7 — Feature Hooks (Unit)

**Test location:** `tests/unit/`
**Dependencies:** `renderHook`, `QueryClientProvider` wrapper, mocked API modules

| Test ID | Target | Source File | Test File | Test Cases |
|---|---|---|---|---|
| U-70 | `useInventoryForm` | `src/features/inventory/hooks/useInventoryForm.ts` | `tests/unit/useInventoryForm.test.ts` | (1) handleChange updates values, (2) handleSubmit with valid data calls inventoryApi.create, (3) handleSubmit with inventoryId calls inventoryApi.update, (4) Invalid data populates errors object, (5) Auto-generates code from supplier+product name (RULE-4), (6) handleSupplierChange updates supplierId |
| U-71 | `useSupplierForm` | `src/features/supplier/hooks/useSupplierForm.ts` | `tests/unit/useSupplierForm.test.ts` | (1) handleChange updates values, (2) Auto-generates generatedId on companyName change (RULE-3), (3) handleSubmit creates when no supplierId, (4) handleSubmit updates when supplierId set, (5) Invalid data populates errors |
| U-72 | `useCompanyForm` | `src/features/company/hooks/useCompanyForm.ts` | `tests/unit/useCompanyForm.test.ts` | (1) Pre-fills values when existing company loaded, (2) isEdit=true when company exists, (3) Auto-generates ID from companyName (RULE-3), (4) handleSubmit calls create when new, (5) handleSubmit calls update when editing, (6) Invalid data populates errors |
| U-73 | `useUserForm` | `src/features/users/hooks/useUserForm.ts` | `tests/unit/useUserForm.test.ts` | (1) handleChange updates values, (2) handleSubmit creates with all fields, (3) handleSubmit updates excluding username, (4) Password mismatch populates errors, (5) Short password populates errors |
| U-74 | `useInventorySearch` | `src/features/inventory/hooks/useInventorySearch.ts` | `tests/unit/useInventorySearch.test.ts` | (1) Initial searchTerm is empty, (2) setSearchTerm updates searchTerm, (3) Debounced value drives query after SEARCH_DEBOUNCE_MS |
| U-75 | `useSupplierSearch` | `src/features/supplier/hooks/useSupplierSearch.ts` | `tests/unit/useSupplierSearch.test.ts` | (1) Initial searchTerm is empty, (2) setSearchTerm updates, (3) Debounced query fires |
| U-76 | `useDashboard` | `src/features/dashboard/hooks/useDashboard.ts` | `tests/unit/useDashboard.test.ts` | (1) Initial activeTab is 'inventory', (2) Inventory query fires on mount, (3) Supplier query disabled when activeTab='inventory' (RULE-9), (4) setActiveTab('supplier') enables supplier query |
| U-77 | `useInventoryList` | `src/features/inventory/hooks/useInventoryList.ts` | `tests/unit/useInventoryList.test.ts` | (1) Calls inventoryApi.list with params, (2) Uses staleTime 30000 |
| U-78 | `useSupplierList` | `src/features/supplier/hooks/useSupplierList.ts` | `tests/unit/useSupplierList.test.ts` | (1) Calls supplierApi.list, (2) Respects enabled=false flag |
| U-79 | `useUserList` | `src/features/users/hooks/useUserList.ts` | `tests/unit/useUserList.test.ts` | (1) Calls userApi.list, (2) Uses staleTime 30000 |

---

## Category 8 — Page Components (Integration)

**Test location:** `tests/integration/`
**Dependencies:** `renderWithProviders` helper (full provider stack), mocked API responses

| Test ID | Target | Source File | Test File | Test Cases |
|---|---|---|---|---|
| I-01 | `DashboardPage` | `src/features/dashboard/components/DashboardPage.tsx` | `tests/integration/DashboardPage.test.tsx` | (1) Loads and displays company header, (2) Inventory grid shows items, (3) Supplier tab lazy-loads on click (RULE-9), (4) Shows spinner while loading |
| I-02 | `InventoryListPage` | `src/features/inventory/components/InventoryListPage.tsx` | `tests/integration/InventoryListPage.test.tsx` | (1) Renders inventory list, (2) Search filters results (RULE-8), (3) Delete shows confirm dialog (RULE-6), (4) Confirm delete removes item, (5) Cancel delete preserves item |
| I-03 | `InventoryAddPage` | `src/features/inventory/components/InventoryAddPage.tsx` | `tests/integration/InventoryAddPage.test.tsx` | (1) Loads supplier dropdown, (2) Valid submit creates item + shows toast + navigates, (3) Auto-generates item code (RULE-4), (4) Validation errors shown on empty submit |
| I-04 | `InventoryEditPage` | `src/features/inventory/components/InventoryEditPage.tsx` | `tests/integration/InventoryEditPage.test.tsx` | (1) Pre-populates form from API, (2) Submit updates item + navigates |
| I-05 | `SupplierListPage` | `src/features/supplier/components/SupplierListPage.tsx` | `tests/integration/SupplierListPage.test.tsx` | (1) Renders supplier list, (2) Search filters (RULE-8), (3) Delete with confirmation (RULE-7), (4) Confirm deletes, (5) Cancel preserves |
| I-06 | `SupplierAddPage` | `src/features/supplier/components/SupplierAddPage.tsx` | `tests/integration/SupplierAddPage.test.tsx` | (1) Submit creates supplier + toast + navigates, (2) Shows generated ID (RULE-3), (3) Validation errors on empty submit |
| I-07 | `SupplierEditPage` | `src/features/supplier/components/SupplierEditPage.tsx` | `tests/integration/SupplierEditPage.test.tsx` | (1) Pre-populates form, (2) Submit updates supplier |
| I-08 | `CompanySetupPage` | `src/features/company/components/CompanySetupPage.tsx` | `tests/integration/CompanySetupPage.test.tsx` | (1) Creates company on first setup, (2) Updates existing company, (3) Auto-generates ID (RULE-3), (4) Currency dropdown works (RULE-10) |
| I-09 | `UserListPage` | `src/features/users/components/UserListPage.tsx` | `tests/integration/UserListPage.test.tsx` | (1) Renders user list, (2) Delete with confirmation, (3) Edit navigates |
| I-10 | `UserAddPage` | `src/features/users/components/UserAddPage.tsx` | `tests/integration/UserAddPage.test.tsx` | (1) Submit creates user + toast + navigates, (2) Validation errors shown |
| I-11 | `UserEditPage` | `src/features/users/components/UserEditPage.tsx` | `tests/integration/UserEditPage.test.tsx` | (1) Pre-populates from API, (2) Username disabled, (3) Submit updates |
| I-12 | `LoginPage` | `src/features/auth/components/LoginPage.tsx` | `tests/integration/LoginPage.test.tsx` | (1) Successful login navigates to /, (2) Failed login shows error, (3) Preserves redirect location |
| I-13 | `AppLayout` | `src/components/layout/AppLayout.tsx` | `tests/integration/AppLayout.test.tsx` | (1) Shows navigation links, (2) Admin sees Users link, (3) Staff does NOT see Users link, (4) Logout clears session |

---

## Category 9 — API Services (Unit)

**Test location:** `tests/unit/`
**Dependencies:** Mocked global `fetch` via `vi.fn()`

| Test ID | Target | Source File | Test File | Test Cases |
|---|---|---|---|---|
| A-01 | `apiClient` | `src/services/apiClient.ts` | `tests/unit/apiClient.test.ts` | (1) Successful request returns parsed JSON, (2) 400 throws ApiError with parsed body, (3) 500 throws ApiError with fallback message, (4) Includes credentials: 'include', (5) Sets Content-Type: application/json, (6) Prepends VITE_API_BASE_URL |
| A-02 | `inventoryApi` | `src/features/inventory/api/inventoryApi.ts` | `tests/unit/inventoryApi.test.ts` | (1) list() calls GET /inventory, (2) list(params) appends query string, (3) getById(id) calls GET /inventory/{id}, (4) create() sends POST with body, (5) update(id, data) sends PUT to /inventory/{id}, (6) delete(id) sends DELETE to /inventory/{id} |
| A-03 | `supplierApi` | `src/features/supplier/api/supplierApi.ts` | `tests/unit/supplierApi.test.ts` | (1) list() calls GET /suppliers, (2) list(params) appends query, (3) getById calls GET /suppliers/{id}, (4) create sends POST, (5) update sends PUT, (6) delete sends DELETE |
| A-04 | `companyApi` | `src/features/company/api/companyApi.ts` | `tests/unit/companyApi.test.ts` | (1) get() calls GET /company, (2) create() sends POST, (3) update() sends PUT |
| A-05 | `authApi` | `src/features/auth/api/authApi.ts` | `tests/unit/authApi.test.ts` | (1) login() sends POST /auth/login with body, (2) logout() sends POST /auth/logout, (3) me() sends GET /auth/me |
| A-06 | `userApi` | `src/features/users/api/userApi.ts` | `tests/unit/userApi.test.ts` | (1) list() calls GET /users, (2) getById calls GET /users/{id}, (3) create sends POST, (4) update sends PUT, (5) delete sends DELETE |

---

## Category Summary

| Category | Type | Test IDs | Estimated Cases |
|---|---|---|---|
| 1 — Pure Functions | Unit | U-01 to U-12 | ~45 |
| 2 — Shared Hooks | Unit | U-20 to U-22 | ~15 |
| 3 — Auth Context | Unit | U-30 | ~6 |
| 4 — Shared Components | Unit | U-40 to U-47 | ~30 |
| 5 — Feature Forms | Unit | U-50 to U-54 | ~25 |
| 6 — Auth Guards | Unit | U-60 to U-62 | ~9 |
| 7 — Feature Hooks | Unit | U-70 to U-79 | ~35 |
| 8 — Page Components | Integration | I-01 to I-13 | ~40 |
| 9 — API Services | Unit | A-01 to A-06 | ~30 |
| **Total** | | **56 test IDs** | **~235** |
