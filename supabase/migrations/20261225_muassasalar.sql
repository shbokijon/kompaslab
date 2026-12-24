-- 2026-12-25: Muassasalar (B2B): maktab yoki OTM uchun oʻrinli paket.
--   Tashkilot → masʼul(lar) → havola orqali qoʻshilgan oʻquvchilar → masʼul tasdiqlagach kompas_access_grants.
--   Jadvallarga toʻgʻridan-toʻgʻri kirish yoʻq (RLS yoqiq, siyosat yoʻq): hammasi quyidagi RPC lar orqali.
--   Masʼul ism, sinf va jarayonni koʻradi; telefon, email va javob matnlari unga berilmaydi.

create table if not exists public.orgs (
  id          uuid primary key default gen_random_uuid(),
  name        text not null check (length(trim(name)) between 2 and 120),
  seats       int  not null check (seats between 1 and 2000),
  kind        text not null default 'trial' check (kind in ('trial','paid')),
  price_som   bigint check (price_som is null or price_som >= 0),
  groups      text[] not null default array['9-sinf','10-sinf','11-sinf'],
  starts_at   timestamptz not null default now(),
  expires_at  timestamptz not null,
  closed_at   timestamptz,
  join_code   text not null unique default substr(replace(gen_random_uuid()::text,'-',''),1,12),
  created_by  uuid references public.profiles(id) on delete set null,
  created_at  timestamptz not null default now(),
  check (expires_at > starts_at)
);
create table if not exists public.org_courses (
  org_id    uuid not null references public.orgs(id) on delete cascade,
  course_id uuid not null references public.courses(id) on delete cascade,
  primary key (org_id, course_id)
);
create table if not exists public.org_managers (
  org_id     uuid not null references public.orgs(id) on delete cascade,
  user_id    uuid not null references public.profiles(id) on delete cascade,
  added_at   timestamptz not null default now(),
  primary key (org_id, user_id)
);
create table if not exists public.org_members (
  org_id     uuid not null references public.orgs(id) on delete cascade,
  user_id    uuid not null references public.profiles(id) on delete cascade,
  full_name  text not null check (length(full_name) between 3 and 120),
  grp        text not null,
  status     text not null default 'pending' check (status in ('pending','active','removed')),
  joined_at  timestamptz not null default now(),
  decided_at timestamptz,
  decided_by uuid references public.profiles(id) on delete set null,
  primary key (org_id, user_id)
);
create index if not exists org_members_user on public.org_members(user_id);
create index if not exists org_managers_user on public.org_managers(user_id);
create index if not exists org_courses_course on public.org_courses(course_id);

alter table public.orgs         enable row level security;
alter table public.org_courses  enable row level security;
alter table public.org_managers enable row level security;
alter table public.org_members  enable row level security;
revoke all on public.orgs, public.org_courses, public.org_managers, public.org_members from anon, authenticated;

alter table public.kompas_access_grants add column if not exists org_id uuid references public.orgs(id) on delete set null;
create index if not exists kompas_grants_org on public.kompas_access_grants(org_id) where org_id is not null;

-- ───────── ichki yordamchilar (mijozga ochiq emas) ─────────
create or replace function public.fn_org_can(p_org uuid)
returns boolean language sql stable security definer set search_path to 'public','pg_temp' as $$
  select public.fn_is_admin() or (public.kompas_account_active() and exists (
    select 1 from public.org_managers m where m.org_id = p_org and m.user_id = auth.uid()));
$$;

-- Ruxsatlarni tashkilot holatiga moslaydi (faqat shu tashkilot bergan yozuvlar)
create or replace function public.fn_org_sync(p_org uuid)
returns void language plpgsql security definer set search_path to 'public','pg_temp' as $$
declare o public.orgs%rowtype;
begin
  select * into o from public.orgs where id = p_org;
  -- ortiqchasi yopiladi
  update public.kompas_access_grants g set revoked_at = now()
   where g.org_id = p_org and g.revoked_at is null and (
     o.closed_at is not null or o.expires_at <= now()
     or not exists (select 1 from public.org_members m where m.org_id = p_org and m.user_id = g.user_id and m.status = 'active')
     or not exists (select 1 from public.org_courses c where c.org_id = p_org and c.course_id = g.course_id));
  if o.closed_at is not null or o.expires_at <= now() then return; end if;
  update public.kompas_access_grants set expires_at = o.expires_at
   where org_id = p_org and revoked_at is null and expires_at is distinct from o.expires_at;
  insert into public.kompas_access_grants(user_id, course_id, module_id, expires_at, reason, granted_by, kind, org_id)
  select m.user_id, c.course_id, null, o.expires_at, 'Muassasa: ' || o.name, coalesce(m.decided_by, o.created_by), 'partner', p_org
    from public.org_members m join public.org_courses c on c.org_id = m.org_id
   where m.org_id = p_org and m.status = 'active'
     and not exists (select 1 from public.kompas_access_grants g
       where g.org_id = p_org and g.user_id = m.user_id and g.course_id = c.course_id and g.revoked_at is null);
end $$;

-- ───────── oʻquvchi ─────────
create or replace function public.fn_org_info(p_code text)
returns jsonb language sql stable security definer set search_path to 'public','pg_temp' as $$
  select jsonb_build_object('name', o.name, 'groups', to_jsonb(o.groups), 'expires_at', o.expires_at,
    'state', case when o.closed_at is not null or o.expires_at <= now() then 'closed'
                  when (select count(*) from public.org_members m where m.org_id = o.id and m.status <> 'removed') >= o.seats then 'full'
                  else 'open' end)
  from public.orgs o where o.join_code = lower(trim(p_code));
$$;

create or replace function public.fn_org_join(p_code text, p_name text, p_group text)
returns jsonb language plpgsql security definer set search_path to 'public','pg_temp' as $$
declare o public.orgs%rowtype; v_uid uuid := auth.uid(); v_st text; v_name text := regexp_replace(trim(coalesce(p_name,'')), '\s+', ' ', 'g');
begin
  if v_uid is null or not public.kompas_account_active() then raise exception 'ACCESS_DENIED' using errcode = '42501'; end if;
  select * into o from public.orgs where join_code = lower(trim(p_code)) for update;  -- oʻrin sanogʻi uchun qulf
  if not found then raise exception 'ORG_NOT_FOUND'; end if;
  select status into v_st from public.org_members where org_id = o.id and user_id = v_uid;
  if v_st is not null then return jsonb_build_object('ok', true, 'status', v_st); end if;
  if o.closed_at is not null or o.expires_at <= now() then raise exception 'ORG_CLOSED'; end if;
  if length(v_name) not between 3 and 120 or position(' ' in v_name) = 0 then raise exception 'NAME_REQUIRED'; end if;
  if p_group is null or not (p_group = any(o.groups)) then raise exception 'GROUP_REQUIRED'; end if;
  if (select count(*) from public.org_members where org_id = o.id and status <> 'removed') >= o.seats then raise exception 'ORG_FULL'; end if;
  insert into public.org_members(org_id, user_id, full_name, grp) values (o.id, v_uid, v_name, p_group);
  return jsonb_build_object('ok', true, 'status', 'pending');
end $$;

-- Kabinet va /maktab uchun: men aʼzo boʻlgan va men masʼul boʻlgan tashkilotlar
create or replace function public.fn_my_orgs()
returns jsonb language sql stable security definer set search_path to 'public','pg_temp' as $$
  select jsonb_build_object(
    'member', coalesce((select jsonb_agg(jsonb_build_object('name', o.name, 'status', m.status, 'group', m.grp, 'expires_at', o.expires_at,
        'open', m.status = 'active' and o.closed_at is null and o.expires_at > now(),
        'courses', (select jsonb_agg(jsonb_build_object('slug', c.slug, 'title', c.title,
            'modules', (select jsonb_agg(jsonb_build_object('i', d.order_index, 't', d.title) order by d.order_index) from public.modules d where d.course_id = c.id))
            order by (c.slug <> 'bachelor-lab'), c.slug)
          from public.org_courses oc join public.courses c on c.id = oc.course_id where oc.org_id = o.id))
        order by m.joined_at desc)
      from public.org_members m join public.orgs o on o.id = m.org_id where m.user_id = auth.uid()), '[]'::jsonb),
    'manager', coalesce((select jsonb_agg(jsonb_build_object('id', o.id, 'name', o.name) order by o.created_at desc)
      from public.org_managers g join public.orgs o on o.id = g.org_id where g.user_id = auth.uid()), '[]'::jsonb));
$$;

-- ───────── masʼul va admin ─────────
create or replace function public.fn_org_panel(p_org uuid)
returns jsonb language plpgsql stable security definer set search_path to 'public','pg_temp' as $$
declare v jsonb; v_admin boolean := public.fn_is_admin();
begin
  if not public.fn_org_can(p_org) then raise exception 'ACCESS_DENIED' using errcode = '42501'; end if;
  with labs as (
    select c.id, c.slug, c.title, split_part(c.slug, '-', 1) as k
      from public.org_courses oc join public.courses c on c.id = oc.course_id where oc.org_id = p_org
  ), st as (
    select s.user_id, l.slug, s.updated_at,
      case when jsonb_typeof(s.value->'xp') = 'number' then (s.value->>'xp')::numeric else 0 end as xp,
      (select count(*) from jsonb_each(case when jsonb_typeof(s.value->'done') = 'object' then s.value->'done' else '{}'::jsonb end) d
        where d.key ~ '^l\d{1,2}$' and d.value = 'true'::jsonb) as lessons
    from public.org_members m
    join public.kompas_user_state s on s.user_id = m.user_id
    join labs l on s.key like 'kompas\_' || l.k || '\_m%'
    where m.org_id = p_org
  ), agg as (
    select user_id, sum(lessons)::int lessons, count(*) filter (where lessons > 0 or xp > 0)::int started,
      count(*) filter (where xp >= 250)::int finished, max(updated_at) last_state from st group by user_id
  ), bylab as (
    select user_id, jsonb_object_agg(slug, n) j from (select user_id, slug, sum(lessons)::int n from st group by 1, 2) q group by user_id
  )
  select jsonb_build_object(
    'org', (select jsonb_build_object('id', o.id, 'name', o.name, 'seats', o.seats, 'kind', o.kind, 'groups', to_jsonb(o.groups),
        'starts_at', o.starts_at, 'expires_at', o.expires_at, 'closed', o.closed_at is not null or o.expires_at <= now(), 'code', o.join_code)
      from public.orgs o where o.id = p_org),
    'courses', (select jsonb_agg(jsonb_build_object('slug', slug, 'title', title) order by (slug <> 'bachelor-lab'), slug) from labs),
    'members', coalesce((select jsonb_agg(jsonb_build_object('id', m.user_id, 'name', m.full_name, 'group', m.grp, 'status', m.status,
        'joined_at', m.joined_at, 'last_at', nullif(greatest(coalesce(a.last_state, '-infinity'), coalesce(u.last_sign_in_at, '-infinity')), '-infinity'),
        'lessons', coalesce(a.lessons, 0), 'started', coalesce(a.started, 0), 'finished', coalesce(a.finished, 0), 'labs', coalesce(b.j, '{}'::jsonb))
        || case when v_admin then jsonb_build_object('email', p.email, 'phone', p.phone) else '{}'::jsonb end
        order by m.grp, m.full_name)
      from public.org_members m join public.profiles p on p.id = m.user_id join auth.users u on u.id = m.user_id
      left join agg a on a.user_id = m.user_id left join bylab b on b.user_id = m.user_id
      where m.org_id = p_org), '[]'::jsonb)) into v;
  return v;
end $$;

create or replace function public.fn_org_decide(p_org uuid, p_users uuid[], p_action text)
returns jsonb language plpgsql security definer set search_path to 'public','pg_temp' as $$
declare o public.orgs%rowtype; v_n int; v_used int; v_back int;
begin
  if not public.fn_org_can(p_org) then raise exception 'ACCESS_DENIED' using errcode = '42501'; end if;
  if p_action is null or p_action not in ('approve','remove') then raise exception 'BAD_ACTION'; end if;
  select * into o from public.orgs where id = p_org for update;
  if p_action = 'approve' then
    if o.closed_at is not null or o.expires_at <= now() then raise exception 'ORG_CLOSED'; end if;
    select count(*) filter (where status <> 'removed'), count(*) filter (where status = 'removed' and user_id = any(p_users))
      into v_used, v_back from public.org_members where org_id = p_org;
    if v_used + v_back > o.seats then raise exception 'ORG_FULL'; end if;
    update public.org_members set status = 'active', decided_at = now(), decided_by = auth.uid()
     where org_id = p_org and user_id = any(p_users) and status <> 'active';
  else
    update public.org_members set status = 'removed', decided_at = now(), decided_by = auth.uid()
     where org_id = p_org and user_id = any(p_users) and status <> 'removed';
  end if;
  get diagnostics v_n = row_count;
  perform public.fn_org_sync(p_org);
  insert into public.kompas_admin_audit(actor_id, target_id, action, detail)
  values (auth.uid(), null, 'org_' || p_action, jsonb_build_object('org_id', p_org, 'users', to_jsonb(p_users), 'changed', v_n, 'reason', o.name));
  return jsonb_build_object('ok', true, 'changed', v_n);
end $$;

-- ───────── faqat admin ─────────
create or replace function public.kompas_admin_orgs()
returns jsonb language plpgsql stable security definer set search_path to 'public','pg_temp' as $$
begin
  if not public.fn_is_admin() then raise exception 'ACCESS_DENIED' using errcode = '42501'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('id', o.id, 'name', o.name, 'seats', o.seats, 'kind', o.kind, 'price_som', o.price_som,
      'groups', to_jsonb(o.groups), 'starts_at', o.starts_at, 'expires_at', o.expires_at, 'closed_at', o.closed_at, 'code', o.join_code,
      'courses', (select jsonb_agg(c.slug) from public.org_courses oc join public.courses c on c.id = oc.course_id where oc.org_id = o.id),
      'managers', (select jsonb_agg(jsonb_build_object('name', p.full_name, 'email', p.email)) from public.org_managers g join public.profiles p on p.id = g.user_id where g.org_id = o.id),
      'active', (select count(*) from public.org_members m where m.org_id = o.id and m.status = 'active'),
      'pending', (select count(*) from public.org_members m where m.org_id = o.id and m.status = 'pending'))
      order by o.created_at desc) from public.orgs o), '[]'::jsonb);
end $$;

create or replace function public.kompas_admin_org_save(p_id uuid, p_name text, p_seats int, p_kind text, p_price bigint,
  p_starts timestamptz, p_expires timestamptz, p_groups text[], p_courses text[], p_managers text[], p_closed boolean default false)
returns jsonb language plpgsql security definer set search_path to 'public','pg_temp' as $$
declare v_id uuid := p_id; v_miss text; v_used int;
begin
  if not public.fn_is_admin() then raise exception 'ACCESS_DENIED' using errcode = '42501'; end if;
  if coalesce(array_length(p_courses, 1), 0) = 0 then raise exception 'COURSE_REQUIRED'; end if;
  if coalesce(array_length(p_groups, 1), 0) = 0 then raise exception 'GROUP_REQUIRED'; end if;
  select x into v_miss from unnest(p_courses) x where not exists (select 1 from public.courses where slug = x) limit 1;
  if v_miss is not null then raise exception 'COURSE_NOT_FOUND: %', v_miss; end if;
  select x into v_miss from unnest(coalesce(p_managers, '{}')) x
   where not exists (select 1 from public.profiles where lower(email) = lower(trim(x))) limit 1;
  if v_miss is not null then raise exception 'MANAGER_NOT_FOUND: %', v_miss; end if;
  if v_id is null then
    insert into public.orgs(name, seats, kind, price_som, groups, starts_at, expires_at, created_by)
    values (trim(p_name), p_seats, p_kind, p_price, p_groups, p_starts, p_expires, auth.uid()) returning id into v_id;
  else
    perform 1 from public.orgs where id = v_id for update;
    if not found then raise exception 'ORG_NOT_FOUND'; end if;
    select count(*) into v_used from public.org_members where org_id = v_id and status <> 'removed';
    if p_seats < v_used then raise exception 'SEATS_TOO_LOW'; end if;
    update public.orgs set name = trim(p_name), seats = p_seats, kind = p_kind, price_som = p_price, groups = p_groups,
      starts_at = p_starts, expires_at = p_expires, closed_at = case when p_closed then coalesce(closed_at, now()) end where id = v_id;
  end if;
  delete from public.org_courses where org_id = v_id;
  insert into public.org_courses select v_id, id from public.courses where slug = any(p_courses);
  delete from public.org_managers where org_id = v_id
    and user_id not in (select id from public.profiles where lower(email) in (select lower(trim(x)) from unnest(coalesce(p_managers, '{}')) x));
  insert into public.org_managers(org_id, user_id)
    select v_id, id from public.profiles where lower(email) in (select lower(trim(x)) from unnest(coalesce(p_managers, '{}')) x) on conflict do nothing;
  perform public.fn_org_sync(v_id);
  insert into public.kompas_admin_audit(actor_id, target_id, action, detail)
  values (auth.uid(), null, 'org_save', jsonb_build_object('org_id', v_id, 'seats', p_seats, 'expires', p_expires, 'managers', to_jsonb(p_managers), 'reason', trim(p_name)));
  return jsonb_build_object('ok', true, 'id', v_id);
end $$;

revoke all on function public.fn_org_can(uuid), public.fn_org_sync(uuid) from public, anon, authenticated;
revoke all on function public.fn_org_info(text), public.fn_org_join(text,text,text), public.fn_my_orgs(), public.fn_org_panel(uuid),
  public.fn_org_decide(uuid,uuid[],text), public.kompas_admin_orgs(),
  public.kompas_admin_org_save(uuid,text,int,text,bigint,timestamptz,timestamptz,text[],text[],text[],boolean) from public, anon, authenticated;
grant execute on function public.fn_org_info(text) to anon, authenticated;
grant execute on function public.fn_org_join(text,text,text), public.fn_my_orgs(), public.fn_org_panel(uuid),
  public.fn_org_decide(uuid,uuid[],text), public.kompas_admin_orgs(),
  public.kompas_admin_org_save(uuid,text,int,text,bigint,timestamptz,timestamptz,text[],text[],text[],boolean) to authenticated;
