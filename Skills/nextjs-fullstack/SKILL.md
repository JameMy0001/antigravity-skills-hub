---
name: nextjs-fullstack
description: Fullstack Next.js 16+ App Router engineering, React 19 Server Components and Actions, proxy.ts routing boundaries, explicit "use cache" strategies, and Tailwind CSS v4.
aliases:
  - nextjs
  - next16
  - nextjs-fullstack
  - app-router
  - server-components
  - server-actions
category: "04 - Web & Frontend"
tags:
  - agent-skill
  - nextjs
  - react
  - tailwind-v4
  - fullstack
  - frontend
  - stage-4
---

# Next.js 16+ Fullstack & App Router Architecture

Production guidelines for modern fullstack Next.js 16+ applications utilizing Turbopack, React 19 Server Components (RSC), explicit caching (`"use cache"`), async request boundaries, `proxy.ts`, and Tailwind CSS v4.

> **Version Verification**: Before writing non-trivial Next.js APIs, inspect `node_modules/next/dist/docs` if present in the workspace or query the `context7` MCP server for the installed Next.js version.

---

## Core Architectural Principles

1. **Server Components by Default (React 19)**:
   - Keep components as React Server Components (RSC) by default for zero client bundle overhead and direct backend/database access.
   - Add `'use client'` only at leaf nodes requiring interactivity, browser APIs, or React client hooks (`useState`, `useActionState`, `useEffect`).
   - Do not use removed React 19 legacy patterns (string refs, `defaultProps` on function components).

2. **Mandatory Async Request Boundaries**:
   - In Next.js 15/16+, `params`, `searchParams`, `cookies()`, and `headers()` are asynchronous. Always `await` them:
     ```tsx
     export default async function Page({
       params,
       searchParams,
     }: {
       params: Promise<{ id: string }>;
       searchParams: Promise<{ tab?: string }>;
     }) {
       const { id } = await params;
       const { tab } = await searchParams;
       // ...
     }
     ```

3. **Explicit Caching (`"use cache"`) & Tag Invalidation**:
   - Prefer explicit opt-in caching with the `"use cache"` directive, `cacheTag()`, and `cacheLife()` rather than relying on implicit fetch caching or deprecated `unstable_cache` where Cache Components are enabled.
   - Use `revalidateTag(tag, profile)` / `updateTag(tag)` according to the installed Next.js 16 docs for targeted invalidation after mutations.

4. **Network Boundary (`proxy.ts`)**:
   - Next.js 16 replaces `middleware.ts` with `proxy.ts` (exporting `proxy`) for request interception, redirects, and header rewrites at the routing boundary.
   - Keep auth/authorization verification inside Server Components, Route Handlers, and Server Actions -- never rely solely on `proxy.ts` for security enforcement.

5. **Turbopack Default & Clean Tooling**:
   - Turbopack is the default bundler for both `next dev` and `next build` in Next.js 16+.
   - Run ESLint directly (`eslint .`) rather than removed `next lint`.

6. **Tailwind CSS v4 CSS-First Design Tokens**:
   - Configure design tokens directly in CSS with `@import "tailwindcss";` and `@theme { ... }` instead of legacy `tailwind.config.js`.

---

## Standard Patterns & Recipes

### 1. Server Component with Streaming & Async Params

```tsx
// app/dashboard/[workspaceId]/page.tsx
import { Suspense } from 'react';
import { UserStats } from '@/components/dashboard/user-stats';
import { StatsSkeleton } from '@/components/dashboard/skeletons';

export default async function DashboardPage({
  params,
}: {
  params: Promise<{ workspaceId: string }>;
}) {
  const { workspaceId } = await params;

  return (
    <div className="p-8 space-y-6">
      <h1 className="text-2xl font-semibold tracking-tight">Dashboard</h1>
      <Suspense fallback={<StatsSkeleton />}>
        <UserStats workspaceId={workspaceId} />
      </Suspense>
    </div>
  );
}
```

### 2. Type-Safe Server Action with Zod & React 19 `useActionState`

```ts
// actions/user-actions.ts
'use server';

import { z } from 'zod';
import { revalidateTag } from 'next/cache';

const UpdateProfileSchema = z.object({
  name: z.string().min(2, 'Name must be at least 2 characters'),
  email: z.string().email('Invalid email address'),
});

export type ActionState = {
  success: boolean;
  message?: string;
  errors?: Record<string, string[]>;
};

export async function updateProfile(
  _prevState: ActionState,
  formData: FormData
): Promise<ActionState> {
  const validated = UpdateProfileSchema.safeParse({
    name: formData.get('name'),
    email: formData.get('email'),
  });

  if (!validated.success) {
    return {
      success: false,
      errors: validated.error.flatten().fieldErrors,
    };
  }

  try {
    // Perform authenticated database mutation
    revalidateTag('user-profile', 'max');
    return { success: true, message: 'Profile updated successfully' };
  } catch {
    return { success: false, message: 'Internal server error' };
  }
}
```

---

## Connected Skills

- [[Skills/vercel-composition-patterns/SKILL|vercel-composition-patterns]] -- Compound components & React 19 component APIs
- [[Skills/claude-design/SKILL|claude-design]] -- Atomic UI craft, surface archetypes, and anti-slop diagnostics
- [[Skills/web-design-guidelines/SKILL|web-design-guidelines]] -- Accessibility, focus states, and UI compliance audit
- [[Skills/ui-ux-pro-max/SKILL|ui-ux-pro-max]] -- Searchable design tokens, font pairings, and accessibility rules
- [[Skills/api-design/SKILL|api-design]] -- Route Handlers (`app/api/.../route.ts`) and REST contracts
- [[Skills/tdd-workflow/SKILL|tdd-workflow]] -- Unit and integration tests with Vitest
- [[Skills/playwright-cli/SKILL|playwright-cli]] -- E2E verification and visual checks
