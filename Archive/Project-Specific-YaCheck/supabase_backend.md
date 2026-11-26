<description>Guidelines for Supabase backend, RLS, and Edge Functions in YaCheck platform</description>

When working in the `platform/` directory or dealing with the backend:

1. **Database & Auth**: YaCheck uses Supabase. Ensure Row-Level Security (RLS) is STRICTLY enforced. Protect health data using `auth.uid()`.
2. **Privacy Model**: Account creation accepts only a username and password. The mapping is kept in the private schema and is NEVER readable by mobile clients.
3. **Edge Functions**: Use `--no-verify-jwt` for auth-related edge functions (`register-username`, `login-username`, `recover-username`) as users have no token prior to login.
4. **Caregiver Access**: Health records are isolated. Only explicit consent allows a caregiver to read data. Device tokens for Expo Push are isolated in a client-unreadable table.
5. **Migrations**: Place all schema changes in `supabase/migrations/`. 
