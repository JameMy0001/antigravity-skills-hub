<description>Guidelines for React 19 + Vite Admin portal development in YaCheck</description>

When working in the `admin/` directory:

1. **Stack**: Use React 19 and Vite. TypeScript is strictly enforced (`npm run typecheck`).
2. **Data Fetching**: Connect to Supabase backend using `@supabase/supabase-js`.
3. **Admin Access**: Respect role-based admin access (as set in migrations 202607180001 and 202607180002).
4. **Data Visibility**: 
   - Normal users only see active Published catalogue records.
   - Admins handle the Draft/Review/Published workflow.
   - Do NOT expose patient health data (medications, diseases, allergies, adherence) on the admin dashboard, only operational metadata and username metadata.
