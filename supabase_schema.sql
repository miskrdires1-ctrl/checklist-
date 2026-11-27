-- ========================================================================
-- SILICON LABS — SCHOOL SYSTEM CONFIGURATION & GOVERNANCE DASHBOARD
-- SUPABASE POSTGRESQL SCHEMA INITIALIZATION
-- ========================================================================

-- 1. Create the main school configuration audit table
create table if not exists public.silabs_school_configurations (
  id text primary key,
  name text not null,
  tenant_ref text,
  target_date text,
  officer text,
  pm text,
  focal_person text,
  status text not null default 'IN PROGRESS', -- 'APPROVED', 'APPROVED WITH ACTIONS', 'NOT APPROVED', 'IN PROGRESS'
  completion_pct integer not null default 0,
  data jsonb not null default '{}'::jsonb,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null,
  updated_at timestamp with time zone default timezone('utc'::text, now()) not null
);

-- 2. Create index on status and name for fast filtering in Admin Dashboard
create index if not exists idx_silabs_schools_status on public.silabs_school_configurations (status);
create index if not exists idx_silabs_schools_updated on public.silabs_school_configurations (updated_at desc);

-- 3. Enable Row Level Security (RLS)
alter table public.silabs_school_configurations enable row level security;

-- 4. Create permissive policies for public/anon field tech usage (can be restricted as needed)
drop policy if exists "Enable read access for all users" on public.silabs_school_configurations;
create policy "Enable read access for all users"
  on public.silabs_school_configurations
  for select
  using (true);

drop policy if exists "Enable insert and update for all users" on public.silabs_school_configurations;
create policy "Enable insert and update for all users"
  on public.silabs_school_configurations
  for all
  using (true)
  with check (true);

-- 5. Trigger to auto-update 'updated_at' timestamp
create or replace function public.handle_updated_at()
returns trigger as $$
begin
  new.updated_at = timezone('utc'::text, now());
  return new;
end;
$$ language plpgsql;

drop trigger if exists trigger_silabs_updated_at on public.silabs_school_configurations;
create trigger trigger_silabs_updated_at
  before update on public.silabs_school_configurations
  for each row
  execute function public.handle_updated_at();

-- Verification query
select 'Silicon Labs schema initialized successfully' as status;
