-- 2026-11-29 (asoschi): Admin → Xabarlar.
-- Navbat (outreach_queue), toʻlovni boshlaganlar, yuborish oynasi (broadcasts), tarix,
-- bot sozlamalari (cron ishlari, tg_admins), bloklanganlar roʻyxati va email navbati (mail_outbox).
-- Yuborishning oʻzi Edge Function `admin-msg` da (Telegram tokeni va RESEND_API_KEY serverda).
-- Test hisoblari: admin roli yoki shbokijon@gmail.com, kompaslab.uz@gmail.com: segmentlarga kirmaydi.
-- Matnlar amaldagi alifboda (U+02BB, U+02BC); yuborishda yangi alifboga oʻgiriladi.

-- 0. Test hisobi
create or replace function public.fn_msg_is_test(p_uid uuid)
 returns boolean language sql stable security definer
 set search_path to 'public', 'pg_temp'
as $$
  select exists (select 1 from public.profiles p
                  where p.id = p_uid
                    and (p.role = 'admin' or lower(coalesce(p.email, '')) in ('shbokijon@gmail.com', 'kompaslab.uz@gmail.com')));
$$;
revoke all on function public.fn_msg_is_test(uuid) from public, anon, authenticated;

create or replace function public.fn_msg_require_admin()
 returns void language plpgsql stable security definer
 set search_path to 'public', 'pg_temp'
as $$
begin
  if not public.fn_is_admin() then raise exception 'admin only' using errcode = '42501'; end if;
end $$;
revoke all on function public.fn_msg_require_admin() from public, anon;

-- 1. Email navbati (tranzaksion va eʼlon xatlari)
create table if not exists public.mail_outbox (
  id           bigint generated always as identity primary key,
  user_id      uuid references auth.users(id) on delete set null,
  email        text not null,
  kind         text not null,
  dedup_key    text unique,
  subject      text not null,
  body         text not null,
  marketing    boolean not null default false,
  broadcast_id bigint references public.broadcasts(id) on delete set null,
  created_at   timestamptz not null default now(),
  sent_at      timestamptz,
  attempts     int not null default 0,
  last_error   text,
  provider_id  text
);
create index if not exists mail_outbox_unsent_idx on public.mail_outbox (created_at) where sent_at is null;
create index if not exists mail_outbox_user_idx on public.mail_outbox (user_id, created_at desc);
alter table public.mail_outbox enable row level security;
drop policy if exists mail_outbox_admin_read on public.mail_outbox;
create policy mail_outbox_admin_read on public.mail_outbox for select to authenticated
  using ((select public.fn_is_admin()));
comment on table public.mail_outbox is 'Yuboriladigan email navbati (Resend, admin-msg/mail-flush). Yozish faqat trigger va RPC orqali; oʻqish admin.';

-- Email navbatini yuborish (pg_net, tg_flush_secret bilan)
create or replace function public.fn_mail_kick()
 returns void language plpgsql security definer
 set search_path to 'public', 'pg_temp'
as $$
declare s text;
begin
  if not exists (select 1 from public.mail_outbox where sent_at is null and attempts < 5) then return; end if;
  select decrypted_secret into s from vault.decrypted_secrets where name = 'tg_flush_secret';
  if s is null then return; end if;
  perform net.http_post(
    url     := 'https://usxpkmbjrdllnitlzdpq.supabase.co/functions/v1/admin-msg/mail-flush',
    headers := jsonb_build_object('Content-Type', 'application/json', 'x-kompas-flush', s),
    body    := '{}'::jsonb,
    timeout_milliseconds := 30000);
exception when others then
  raise warning 'fn_mail_kick: %', sqlerrm;
end $$;
revoke all on function public.fn_mail_kick() from public, anon, authenticated;

-- Toʻlov qabul qilinganda email (avtomatik, tranzaksion). Sinov (S) va test hisoblari kirmaydi.
create or replace function public.fn_mail_on_payment()
 returns trigger language plpgsql security definer
 set search_path to 'public', 'pg_temp'
as $$
declare v_title text; v_slug text; v_exp timestamptz; v_phase int; v_track text; v_tarif text; v_lbl text;
        v_email text; v_name text; v_ref text; v_body text;
begin
  if not (NEW.status in ('confirmed','paid') and (TG_OP = 'INSERT' or OLD.status not in ('confirmed','paid'))) then
    return NEW;
  end if;
  begin
    if coalesce(NEW.kind, '') = 'S' or public.fn_msg_is_test(NEW.user_id) then return NEW; end if;
    select u.email into v_email from auth.users u where u.id = NEW.user_id and u.email_confirmed_at is not null;
    if v_email is null then return NEW; end if;
    select coalesce(nullif(trim(first_name), ''), split_part(coalesce(full_name, ''), ' ', 1)) into v_name
      from public.profiles where id = NEW.user_id;
    select title, slug into v_title, v_slug from public.courses where id = NEW.course_id;
    select e.expires_at, e.phase, e.track into v_exp, v_phase, v_track
      from public.enrollments e where e.user_id = NEW.user_id and e.course_id = NEW.course_id;
    v_ref := coalesce(NEW.kind, '') || coalesce(NEW.ref_no, NEW.order_no)::text;
    v_tarif := case when NEW.plan::text = 'monthly' then '1 ta bosqich' when NEW.plan::text = '6m' then 'Toʻliq dastur' else NEW.plan::text end;
    if NEW.plan::text = 'monthly' and v_phase is not null then
      begin v_lbl := public.fn_tg_phase_label(v_slug, v_phase, v_track); exception when others then v_lbl := null; end;
      v_tarif := v_tarif || ', ' || v_phase || '-bosqich' || coalesce(' (' || v_lbl || ')', '');
    end if;
    v_body := case when nullif(v_name, '') is null then 'Salom!' else 'Salom, ' || v_name || '!' end || E'\n\n'
      || 'Toʻlovingiz qabul qilindi.' || E'\n\n'
      || 'Dastur: ' || coalesce(v_title, '—') || E'\n'
      || 'Tarif: ' || v_tarif || E'\n'
      || coalesce('Muddat: ' || to_char(v_exp at time zone 'Asia/Tashkent', 'DD.MM.YYYY') || ' gacha' || E'\n', '')
      || 'Summa: ' || public.fn_tg_som(NEW.amount) || E'\n'
      || 'Raqam: ' || v_ref || E'\n\n'
      || 'Modullar kabinetingizda ochildi: https://www.kompaslab.uz/dashboard.html' || E'\n\n'
      || 'Savol boʻlsa, shu xatga javob yozing yoki Telegram: https://t.me/yordam_klab_bot';
    insert into public.mail_outbox(user_id, email, kind, dedup_key, subject, body)
    values (NEW.user_id, v_email, 'payment_user', 'mpay:' || NEW.id,
            'Toʻlov qabul qilindi: ' || coalesce(v_title, 'Kompas Lab'), v_body)
    on conflict (dedup_key) do nothing;
    perform public.fn_mail_kick();
  exception when others then
    raise warning 'fn_mail_on_payment: %', sqlerrm;
  end;
  return NEW;
end $$;
revoke all on function public.fn_mail_on_payment() from public, anon, authenticated;
drop trigger if exists trg_mail_payment on public.payments;
create trigger trg_mail_payment after insert or update of status on public.payments
  for each row execute function public.fn_mail_on_payment();

-- Obuna tugashi: 3 kun qolganda va tugagan kuni (avtomatik, tranzaksion)
create or replace function public.fn_mail_enqueue_reminders()
 returns integer language plpgsql security definer
 set search_path to 'public', 'pg_temp'
as $$
declare n int := 0; k int; r record; v_d text; v_nm text;
begin
  for r in
    select e.id, e.user_id, e.expires_at, c.title, c.slug, u.email,
           coalesce(nullif(trim(p.first_name), ''), split_part(coalesce(p.full_name, ''), ' ', 1)) as nm,
           case when e.expires_at > now() + interval '2 days' then '3d' else '0d' end as k
      from public.enrollments e
      join public.courses c on c.id = e.course_id
      join auth.users u on u.id = e.user_id and u.email_confirmed_at is not null
      left join public.profiles p on p.id = e.user_id
     where e.payment_status in ('paid','partial') and e.frozen_at is null
       and not public.fn_msg_is_test(e.user_id)
       and ( e.expires_at between now() + interval '2 days' and now() + interval '3 days'
          or e.expires_at between now() - interval '1 day' and now() )
  loop
    v_d := to_char(r.expires_at at time zone 'Asia/Tashkent', 'DD.MM.YYYY');
    v_nm := case when nullif(r.nm, '') is null then 'Salom!' else 'Salom, ' || r.nm || '!' end;
    insert into public.mail_outbox(user_id, email, kind, dedup_key, subject, body)
    values (r.user_id, r.email, 'expiry_' || r.k, 'mexp' || r.k || ':' || r.id || ':' || v_d,
      case when r.k = '3d' then r.title || ': obuna ' || v_d || ' kuni tugaydi'
           else r.title || ': obuna muddati tugadi' end,
      v_nm || E'\n\n' ||
      case when r.k = '3d'
        then r.title || ' boʻyicha obunangiz 3 kundan keyin (' || v_d || ') tugaydi. Shu kuni ochilgan modullar yopiladi.' || E'\n\n'
             || '1 ta bosqich tarifida qolgan kunlar keyingi muddatga qoʻshilmaydi: yangi toʻlov toʻlov kunidan 30 kun ochadi.' || E'\n\n'
             || 'Holat va toʻlov: https://www.kompaslab.uz/' || r.slug || '-narxlar.html'
        else r.title || ' boʻyicha obunangiz ' || v_d || ' kuni tugadi, ochilgan modullar yopildi. Javoblaringiz hisobingizda saqlanadi.' || E'\n\n'
             || 'Davom etish uchun: https://www.kompaslab.uz/' || r.slug || '-narxlar.html'
      end)
    on conflict (dedup_key) do nothing;
    get diagnostics k = row_count;
    n := n + k;
  end loop;
  return n;
end $$;
revoke all on function public.fn_mail_enqueue_reminders() from public, anon, authenticated;

do $$
begin
  perform cron.unschedule(jobid) from cron.job where jobname in ('mail_reminders_daily', 'mail_flush_retry');
  perform cron.schedule('mail_reminders_daily', '12 5 * * *',
    $c$ select public.fn_mail_enqueue_reminders(); select public.fn_mail_kick(); $c$);
  perform cron.schedule('mail_flush_retry', '*/15 * * * *',
    $c$ select public.fn_mail_kick(); $c$);
end $$;

-- 2. Talabalar va segmentlar (test hisoblarisiz)
create or replace function public.fn_msg_students()
 returns table (uid uuid, nm text, full_name text, email text, email_ok boolean, phone text, created_at timestamptz,
                tg_chat bigint, tg_user text, tg_blocked boolean, tg_rem boolean,
                mkt boolean, optout boolean, said_no boolean,
                m0_lab text, m0_fin boolean, m0_last timestamptz, m0_lesson text,
                chk_at timestamptz, chk_lab text, paid_active boolean)
 language sql stable security definer
 set search_path to 'public', 'pg_temp'
as $$
  with m0 as (
    select e.user_id, e.lab, max(e.created_at) as last_at, bool_or(e.lesson = 'yakun') as fin,
           (array_agg(e.lesson order by e.created_at desc) filter (where e.lesson <> 'hub'))[1] as last_lesson
      from public.kompas_m0_events e group by e.user_id, e.lab
  ), m0last as (
    select distinct on (user_id) * from m0 order by user_id, last_at desc
  ), chk as (
    select distinct on (x.user_id) x.user_id, x.happened_at, x.course_slug
      from public.conversion_events x where x.event_name = 'checkout_started'
     order by x.user_id, x.happened_at desc
  )
  select p.id,
         coalesce(nullif(trim(p.first_name), ''), nullif(split_part(trim(coalesce(p.full_name, '')), ' ', 1), '')),
         p.full_name, u.email, u.email_confirmed_at is not null, p.phone, p.created_at,
         l.chat_id, l.tg_username, l.blocked_at is not null, coalesce(l.reminders_on, true),
         coalesce(ep.marketing, false), ep.optout_at is not null,
         exists (select 1 from public.outreach_queue o where o.user_id = p.id and o.reply_key = 'no'),
         m.lab, coalesce(m.fin, false), m.last_at, m.last_lesson,
         c.happened_at, c.course_slug,
         exists (select 1 from public.enrollments e where e.user_id = p.id and e.payment_status in ('paid','partial')
                   and (e.expires_at is null or e.expires_at > now()))
    from public.profiles p
    join auth.users u on u.id = p.id
    left join public.tg_links l on l.user_id = p.id
    left join public.email_prefs ep on ep.user_id = p.id
    left join m0last m on m.user_id = p.id
    left join chk c on c.user_id = p.id
   where not public.fn_msg_is_test(p.id);
$$;
revoke all on function public.fn_msg_students() from public, anon, authenticated;

-- Segment nomlari: all, no_tg, reg_no_m0, m0_stalled, m0_done, checkout_left, paid, lab:<slug>
create or replace function public.kompas_admin_segment(p_segment text, p_channel text, p_kind text default 'marketing')
 returns jsonb language plpgsql stable security definer
 set search_path to 'public', 'pg_temp'
as $$
declare v_out jsonb;
begin
  perform public.fn_msg_require_admin();
  if p_channel not in ('email','telegram','both') then raise exception 'BAD_CHANNEL'; end if;
  if p_kind not in ('marketing','service') then raise exception 'BAD_KIND'; end if;
  with s as (select * from public.fn_msg_students()),
  seg as (
    select s.* from s
     where case
       when p_segment = 'all' then true
       when p_segment = 'no_tg' then s.tg_chat is null or s.tg_blocked
       when p_segment = 'reg_no_m0' then s.m0_lab is null and not s.paid_active
       when p_segment = 'm0_stalled' then s.m0_lab is not null and not s.m0_fin and s.m0_last < now() - interval '3 days' and not s.paid_active
       when p_segment = 'm0_done' then s.m0_fin and not s.paid_active
       when p_segment = 'checkout_left' then s.chk_at > now() - interval '14 days' and not s.paid_active
            and not exists (select 1 from public.payments q where q.user_id = s.uid and q.status in ('paid','confirmed') and q.created_at >= s.chk_at - interval '10 minutes')
       when p_segment = 'paid' then s.paid_active
       when p_segment like 'lab:%' then exists (select 1 from public.kompas_m0_events e where e.user_id = s.uid and e.lab = substr(p_segment, 5))
       else false end
  ),
  dd as (
    select seg.*,
      (seg.tg_chat is not null and not seg.tg_blocked and (p_kind = 'service' or seg.tg_rem)) as tg_ok,
      (seg.email is not null and seg.email_ok and (p_kind = 'service' or (seg.mkt and not seg.optout))) as em_ok,
      (p_kind = 'marketing' and (
         seg.said_no
         or exists (select 1 from public.broadcast_recipients br join public.broadcasts b on b.id = br.broadcast_id
                     where br.user_id = seg.uid and br.status = 'sent' and b.kind = 'marketing' and not b.test_only
                       and br.sent_at > now() - interval '7 days')
         or exists (select 1 from public.outreach_queue o where o.user_id = seg.uid and o.status = 'sent' and o.decided_at > now() - interval '7 days'))) as capped,
      (p_kind = 'marketing' and exists (select 1 from public.broadcast_recipients br join public.broadcasts b on b.id = br.broadcast_id
                     where br.user_id = seg.uid and br.status = 'sent' and b.segment = p_segment and not b.test_only
                       and br.sent_at > now() - interval '14 days')) as seg_cap
    from seg
  )
  select coalesce(jsonb_agg(jsonb_build_object(
      'user_id', d.uid, 'name', coalesce(d.full_name, d.nm, d.email), 'email', d.email, 'phone', d.phone,
      'tg', d.tg_chat is not null and not d.tg_blocked, 'tg_user', d.tg_user,
      'channel', case when p_channel = 'telegram' then 'telegram' when p_channel = 'email' then 'email'
                      when d.tg_ok then 'telegram' else 'email' end,
      'skip', case
         when d.said_no then 'Kerak emas degan'
         when d.seg_cap then 'Bu segment xabari 14 kunda olingan'
         when d.capped then 'Bu hafta xabar olgan'
         when p_channel = 'telegram' and not d.tg_ok then
              case when d.tg_chat is null then 'Telegram ulanmagan' when d.tg_blocked then 'Botni bloklagan' else 'Eslatmalarni oʻchirgan' end
         when p_channel = 'email' and not d.em_ok then
              case when d.email is null or not d.email_ok then 'Email tasdiqlanmagan' when d.optout then 'Xatlarni oʻchirgan' else 'Marketing roziligi yoʻq' end
         when p_channel = 'both' and not d.tg_ok and not d.em_ok then
              case when d.optout then 'Xatlarni oʻchirgan' when not d.email_ok then 'Telegram ham, tasdiqlangan email ham yoʻq' else 'Telegram yoʻq, email roziligi yoʻq' end
         else null end) order by d.created_at desc), '[]'::jsonb)
    into v_out from dd d;
  return v_out;
end $$;
revoke all on function public.kompas_admin_segment(text, text, text) from public, anon;
grant execute on function public.kompas_admin_segment(text, text, text) to authenticated;

-- 3. Eʼlon yaratish: qabul qiluvchilar shu paytdagi segmentdan yoziladi
create or replace function public.kompas_admin_broadcast_create(
  p_kind text, p_segment text, p_channel text, p_subject text, p_body text, p_test_only boolean default true)
 returns bigint language plpgsql security definer
 set search_path to 'public', 'pg_temp'
as $$
declare v_id bigint; r jsonb; v_chat bigint; v_mail text;
begin
  perform public.fn_msg_require_admin();
  if coalesce(trim(p_body), '') = '' then raise exception 'EMPTY_BODY'; end if;
  if char_length(p_body) > 3500 then raise exception 'BODY_TOO_LONG'; end if;
  if p_channel in ('email','both') and coalesce(trim(p_subject), '') = '' then raise exception 'EMPTY_SUBJECT'; end if;
  insert into public.broadcasts(kind, segment, channel, subject, body, test_only)
  values (p_kind, p_segment, p_channel, nullif(trim(p_subject), ''), p_body, coalesce(p_test_only, true))
  returning id into v_id;

  if coalesce(p_test_only, true) then
    -- Sinov: faqat shu adminning oʻziga (Telegram ulangan boʻlsa Telegram, email kanalida email)
    select l.chat_id into v_chat from public.tg_links l where l.user_id = auth.uid() and l.blocked_at is null;
    select u.email into v_mail from auth.users u where u.id = auth.uid();
    if p_channel in ('telegram','both') then
      insert into public.broadcast_recipients(broadcast_id, user_id, channel, status, skip_reason)
      values (v_id, auth.uid(), 'telegram', case when v_chat is null then 'skipped' else 'queued' end,
              case when v_chat is null then 'Admin hisobi Telegramga ulanmagan' end);
    end if;
    if p_channel in ('email','both') then
      insert into public.broadcast_recipients(broadcast_id, user_id, channel, status, skip_reason)
      values (v_id, auth.uid(), 'email', case when v_mail is null then 'skipped' else 'queued' end,
              case when v_mail is null then 'Admin emaili yoʻq' end)
      on conflict do nothing;
    end if;
    return v_id;
  end if;

  for r in select * from jsonb_array_elements(public.kompas_admin_segment(p_segment, p_channel, p_kind)) loop
    insert into public.broadcast_recipients(broadcast_id, user_id, channel, status, skip_reason)
    values (v_id, (r->>'user_id')::uuid, r->>'channel',
            case when r->>'skip' is null then 'queued' else 'skipped' end, r->>'skip')
    on conflict do nothing;
  end loop;
  return v_id;
end $$;
revoke all on function public.kompas_admin_broadcast_create(text, text, text, text, text, boolean) from public, anon;
grant execute on function public.kompas_admin_broadcast_create(text, text, text, text, text, boolean) to authenticated;

create or replace function public.kompas_admin_broadcasts(p_limit int default 30)
 returns jsonb language plpgsql stable security definer
 set search_path to 'public', 'pg_temp'
as $$
begin
  perform public.fn_msg_require_admin();
  return coalesce((select jsonb_agg(x order by x->>'created_at' desc) from (
    select jsonb_build_object('id', b.id, 'kind', b.kind, 'segment', b.segment, 'channel', b.channel,
      'subject', b.subject, 'body', b.body, 'status', b.status, 'test_only', b.test_only,
      'created_at', b.created_at, 'sent_at', b.sent_at,
      'queued', count(*) filter (where br.status = 'queued'), 'sent', count(*) filter (where br.status = 'sent'),
      'failed', count(*) filter (where br.status = 'failed'), 'skipped', count(*) filter (where br.status = 'skipped')) x
      from public.broadcasts b left join public.broadcast_recipients br on br.broadcast_id = b.id
     group by b.id order by b.created_at desc limit greatest(1, least(p_limit, 200))) t), '[]'::jsonb);
end $$;
revoke all on function public.kompas_admin_broadcasts(int) from public, anon;
grant execute on function public.kompas_admin_broadcasts(int) to authenticated;

create or replace function public.kompas_admin_broadcast_cancel(p_id bigint)
 returns void language plpgsql security definer
 set search_path to 'public', 'pg_temp'
as $$
begin
  perform public.fn_msg_require_admin();
  update public.broadcasts set status = 'cancelled' where id = p_id and status = 'draft';
end $$;
revoke all on function public.kompas_admin_broadcast_cancel(bigint) from public, anon;
grant execute on function public.kompas_admin_broadcast_cancel(bigint) to authenticated;

-- 4. Murojaat navbati
create or replace function public.kompas_admin_outreach(p_status text default 'carded')
 returns jsonb language plpgsql stable security definer
 set search_path to 'public', 'pg_temp'
as $$
begin
  perform public.fn_msg_require_admin();
  return coalesce((select jsonb_agg(jsonb_build_object(
      'id', o.id, 'segment', o.segment, 'lab', o.lab, 'ctx', o.ctx, 'variants', o.variants, 'status', o.status,
      'chosen', o.chosen, 'reply_key', o.reply_key, 'last_error', o.last_error,
      'created_at', o.created_at, 'decided_at', o.decided_at, 'replied_at', o.replied_at,
      'user_id', o.user_id, 'name', coalesce(p.full_name, p.email), 'email', p.email, 'phone', p.phone,
      'tg', l.chat_id is not null and l.blocked_at is null, 'tg_user', l.tg_username, 'tg_blocked', l.blocked_at is not null)
      order by o.created_at desc)
    from public.outreach_queue o
    left join public.profiles p on p.id = o.user_id
    left join public.tg_links l on l.user_id = o.user_id
   where case when p_status = 'open' then o.status in ('new','carded')
              when p_status = 'all' then true else o.status = p_status end
     and o.created_at > now() - interval '60 days'), '[]'::jsonb);
end $$;
revoke all on function public.kompas_admin_outreach(text) from public, anon;
grant execute on function public.kompas_admin_outreach(text) to authenticated;

-- Oʻtkazib yuborish yoki "qoʻlda yubordim". Yuborish (Telegram) admin-msg orqali.
create or replace function public.kompas_admin_outreach_mark(p_id bigint, p_act text)
 returns text language plpgsql security definer
 set search_path to 'public', 'pg_temp'
as $$
declare v_status text;
begin
  perform public.fn_msg_require_admin();
  if p_act not in ('skip','manual') then raise exception 'BAD_ACT'; end if;
  update public.outreach_queue
     set status = case when p_act = 'skip' then 'skipped' else 'manual' end, decided_at = now(),
         last_error = case when p_act = 'manual' then 'admin panel: qoʻlda yuborildi' else last_error end
   where id = p_id and status in ('new','carded')
  returning status into v_status;
  if v_status is null then raise exception 'ALREADY_DECIDED'; end if;
  return v_status;
end $$;
revoke all on function public.kompas_admin_outreach_mark(bigint, text) from public, anon;
grant execute on function public.kompas_admin_outreach_mark(bigint, text) to authenticated;

-- 5. Toʻlovni boshlaganlar (test hisoblarisiz)
create or replace function public.kompas_admin_checkouts(p_days int default 30)
 returns jsonb language plpgsql stable security definer
 set search_path to 'public', 'pg_temp'
as $$
begin
  perform public.fn_msg_require_admin();
  return coalesce((select jsonb_agg(jsonb_build_object(
      'at', x.happened_at, 'lab', x.course_slug, 'plan', x.properties->>'plan',
      'title', (select c.title from public.courses c where c.slug = x.course_slug),
      'user_id', x.user_id, 'name', coalesce(p.full_name, p.email), 'email', p.email, 'phone', p.phone,
      'tg', l.chat_id is not null and l.blocked_at is null, 'tg_user', l.tg_username,
      'order', (select jsonb_build_object('ref', coalesce(q.kind, '') || coalesce(q.ref_no, q.order_no)::text, 'status', q.status, 'at', q.created_at)
                  from public.payments q where q.user_id = x.user_id and q.created_at >= x.happened_at - interval '10 minutes'
                 order by q.created_at limit 1),
      'paid', exists (select 1 from public.payments q where q.user_id = x.user_id and q.status in ('paid','confirmed') and q.created_at >= x.happened_at - interval '10 minutes'),
      'outreach', (select jsonb_build_object('id', o.id, 'status', o.status, 'reply', o.reply_key)
                     from public.outreach_queue o where o.user_id = x.user_id and o.segment = 'checkout_left'
                    order by o.created_at desc limit 1))
      order by x.happened_at desc)
    from public.conversion_events x
    left join public.profiles p on p.id = x.user_id
    left join public.tg_links l on l.user_id = x.user_id
   where x.event_name = 'checkout_started'
     and x.happened_at > now() - make_interval(days => greatest(1, least(p_days, 365)))
     and x.user_id is not null and not public.fn_msg_is_test(x.user_id)), '[]'::jsonb);
end $$;
revoke all on function public.kompas_admin_checkouts(int) from public, anon;
grant execute on function public.kompas_admin_checkouts(int) to authenticated;

-- 6. Tarix: kim, qachon, qaysi kanal, qaysi matn, yetdimi, javob
create or replace function public.kompas_admin_msg_history(p_days int default 30, p_user uuid default null)
 returns jsonb language plpgsql stable security definer
 set search_path to 'public', 'pg_temp'
as $$
declare d interval := make_interval(days => greatest(1, least(p_days, 365)));
begin
  perform public.fn_msg_require_admin();
  return coalesce((select jsonb_agg(h order by h->>'at' desc) from (
    -- Murojaat kartalari
    select jsonb_build_object('src', 'outreach', 'at', coalesce(o.decided_at, o.created_at), 'user_id', o.user_id,
      'name', coalesce(p.full_name, p.email), 'channel', case when o.status = 'manual' then 'qoʻlda' else 'telegram' end,
      'what', o.segment, 'text', case when o.chosen is not null then o.variants->o.chosen->>'t' end,
      'status', o.status, 'reply', o.reply_key, 'error', o.last_error) h
      from public.outreach_queue o left join public.profiles p on p.id = o.user_id
     where o.status in ('sent','manual','failed') and coalesce(o.decided_at, o.created_at) > now() - d
       and (p_user is null or o.user_id = p_user)
    union all
    -- Talabalar botidan ketgan xabarlar (toʻlov, muddat, eslatma)
    select jsonb_build_object('src', 'tg_outbox', 'at', coalesce(t.sent_at, t.created_at), 'user_id', l.user_id,
      'name', coalesce(p.full_name, p.email, t.chat_id::text), 'channel', 'telegram', 'what', t.kind, 'text', t.text_src,
      'status', case when t.sent_at is not null then 'sent' when t.attempts >= 5 then 'failed' else 'queued' end,
      'reply', null, 'error', t.last_error)
      from public.tg_outbox t left join public.tg_links l on l.chat_id = t.chat_id left join public.profiles p on p.id = l.user_id
     where t.bot = 'user' and t.kind <> 'test' and t.created_at > now() - d
       and (p_user is null or l.user_id = p_user)
    union all
    -- Eʼlonlar
    select jsonb_build_object('src', 'broadcast', 'at', coalesce(br.sent_at, b.created_at), 'user_id', br.user_id,
      'name', coalesce(p.full_name, p.email), 'channel', br.channel,
      'what', case when b.test_only then 'sinov: ' else '' end || b.segment, 'text', b.body,
      'status', br.status, 'reply', null, 'error', coalesce(br.error, br.skip_reason))
      from public.broadcast_recipients br join public.broadcasts b on b.id = br.broadcast_id
      left join public.profiles p on p.id = br.user_id
     where br.status <> 'queued' and coalesce(br.sent_at, b.created_at) > now() - d
       and (p_user is null or br.user_id = p_user)
    union all
    -- Tranzaksion emaillar
    select jsonb_build_object('src', 'mail', 'at', coalesce(m.sent_at, m.created_at), 'user_id', m.user_id,
      'name', coalesce(p.full_name, m.email), 'channel', 'email', 'what', m.kind, 'text', m.subject,
      'status', case when m.sent_at is not null then 'sent' when m.attempts >= 5 then 'failed' else 'queued' end,
      'reply', null, 'error', m.last_error)
      from public.mail_outbox m left join public.profiles p on p.id = m.user_id
     where m.broadcast_id is null and m.created_at > now() - d
       and (p_user is null or m.user_id = p_user)
  ) z), '[]'::jsonb);
end $$;
revoke all on function public.kompas_admin_msg_history(int, uuid) from public, anon;
grant execute on function public.kompas_admin_msg_history(int, uuid) to authenticated;

-- 7. Bloklanganlar va oʻchirganlar
create or replace function public.kompas_admin_msg_blocked()
 returns jsonb language plpgsql stable security definer
 set search_path to 'public', 'pg_temp'
as $$
begin
  perform public.fn_msg_require_admin();
  return coalesce((select jsonb_agg(x order by x->>'at' desc nulls last) from (
    select jsonb_build_object('user_id', l.user_id, 'name', coalesce(p.full_name, p.email), 'what', 'Botni bloklagan',
                              'at', l.blocked_at, 'tg_user', l.tg_username) x
      from public.tg_links l left join public.profiles p on p.id = l.user_id where l.blocked_at is not null
    union all
    select jsonb_build_object('user_id', l.user_id, 'name', coalesce(p.full_name, p.email), 'what', 'Eslatmalarni oʻchirgan (/toxtat)',
                              'at', null, 'tg_user', l.tg_username)
      from public.tg_links l left join public.profiles p on p.id = l.user_id where l.blocked_at is null and not l.reminders_on
    union all
    select jsonb_build_object('user_id', e.user_id, 'name', coalesce(p.full_name, p.email), 'what', 'Email xatlarini oʻchirgan',
                              'at', e.optout_at, 'tg_user', null)
      from public.email_prefs e left join public.profiles p on p.id = e.user_id where e.optout_at is not null
    union all
    select jsonb_build_object('user_id', o.user_id, 'name', coalesce(p.full_name, p.email), 'what', 'Murojaatga "Kerak emas" degan',
                              'at', o.replied_at, 'tg_user', null)
      from public.outreach_queue o left join public.profiles p on p.id = o.user_id where o.reply_key = 'no'
  ) t), '[]'::jsonb);
end $$;
revoke all on function public.kompas_admin_msg_blocked() from public, anon;
grant execute on function public.kompas_admin_msg_blocked() to authenticated;

-- Bloklashni qoʻlda olib tashlash (masalan, odam botni qayta ochgan) yoki eslatmani qayta yoqish
create or replace function public.kompas_admin_msg_unblock(p_user uuid, p_what text)
 returns void language plpgsql security definer
 set search_path to 'public', 'pg_temp'
as $$
begin
  perform public.fn_msg_require_admin();
  if p_what = 'tg' then update public.tg_links set blocked_at = null where user_id = p_user;
  else raise exception 'BAD_WHAT'; end if;
end $$;
revoke all on function public.kompas_admin_msg_unblock(uuid, text) from public, anon;
grant execute on function public.kompas_admin_msg_unblock(uuid, text) to authenticated;

-- 8. Bot sozlamalari: cron ishlari va adminlar
create or replace function public.kompas_admin_bot_jobs()
 returns jsonb language plpgsql stable security definer
 set search_path to 'public', 'pg_temp'
as $$
begin
  perform public.fn_msg_require_admin();
  return coalesce((select jsonb_agg(jsonb_build_object(
      'job', j.jobname, 'schedule', j.schedule, 'active', j.active,
      'last_at', r.start_time, 'last_status', r.status, 'last_msg', left(r.return_message, 200))
      order by j.jobname)
    from cron.job j
    left join lateral (select d.start_time, d.status, d.return_message from cron.job_run_details d
                        where d.jobid = j.jobid order by d.start_time desc limit 1) r on true
   where j.jobname in ('admin_digest_daily','outreach_hourly','tg_flush_retry','tg_reminders_daily','mail_reminders_daily','mail_flush_retry')), '[]'::jsonb);
end $$;
revoke all on function public.kompas_admin_bot_jobs() from public, anon;
grant execute on function public.kompas_admin_bot_jobs() to authenticated;

create or replace function public.kompas_admin_bot_job_set(p_job text, p_active boolean)
 returns void language plpgsql security definer
 set search_path to 'public', 'pg_temp'
as $$
declare v_id bigint;
begin
  perform public.fn_msg_require_admin();
  if p_job not in ('admin_digest_daily','outreach_hourly','tg_reminders_daily','mail_reminders_daily') then
    raise exception 'BAD_JOB';
  end if;
  select jobid into v_id from cron.job where jobname = p_job;
  if v_id is null then raise exception 'NO_JOB'; end if;
  perform cron.alter_job(job_id := v_id, active := p_active);
  insert into public.kompas_admin_audit(actor_id, action, detail)
  values (auth.uid(), 'bot_job_set', jsonb_build_object('job', p_job, 'active', p_active));
end $$;
revoke all on function public.kompas_admin_bot_job_set(text, boolean) from public, anon;
grant execute on function public.kompas_admin_bot_job_set(text, boolean) to authenticated;

create or replace function public.kompas_admin_tg_admins()
 returns jsonb language plpgsql stable security definer
 set search_path to 'public', 'pg_temp'
as $$
begin
  perform public.fn_msg_require_admin();
  return coalesce((select jsonb_agg(jsonb_build_object('chat_id', a.chat_id, 'label', a.label, 'active', a.active,
                                                        'added_at', a.added_at, 'owner', a.chat_id = 255077744) order by a.added_at)
                     from public.tg_admins a), '[]'::jsonb);
end $$;
revoke all on function public.kompas_admin_tg_admins() from public, anon;
grant execute on function public.kompas_admin_tg_admins() to authenticated;

create or replace function public.kompas_admin_tg_admin_set(p_chat bigint, p_label text, p_active boolean)
 returns void language plpgsql security definer
 set search_path to 'public', 'pg_temp'
as $$
begin
  perform public.fn_msg_require_admin();
  if p_chat is null or p_chat <= 0 then raise exception 'BAD_CHAT'; end if;
  if p_chat = 255077744 and not p_active then raise exception 'OWNER_STAYS'; end if;
  insert into public.tg_admins(chat_id, label, active) values (p_chat, left(coalesce(nullif(trim(p_label), ''), 'admin'), 60), p_active)
  on conflict (chat_id) do update set label = coalesce(nullif(trim(excluded.label), ''), public.tg_admins.label), active = excluded.active;
  insert into public.kompas_admin_audit(actor_id, action, detail)
  values (auth.uid(), 'tg_admin_set', jsonb_build_object('chat_id', p_chat, 'active', p_active));
end $$;
revoke all on function public.kompas_admin_tg_admin_set(bigint, text, boolean) from public, anon;
grant execute on function public.kompas_admin_tg_admin_set(bigint, text, boolean) to authenticated;

-- 9. Umumiy hisob (Xabarlar boʻlimi tepasi va menyu belgisi)
create or replace function public.kompas_admin_msg_overview()
 returns jsonb language plpgsql stable security definer
 set search_path to 'public', 'pg_temp'
as $$
begin
  perform public.fn_msg_require_admin();
  return (select jsonb_build_object(
    'students', count(*), 'tg', count(*) filter (where tg_chat is not null and not tg_blocked),
    'email_ok', count(*) filter (where email_ok), 'consent', count(*) filter (where mkt and not optout),
    'blocked', count(*) filter (where tg_blocked) + count(*) filter (where optout),
    'cards', (select count(*) from public.outreach_queue where status in ('new','carded')),
    'checkouts7', (select count(distinct x.user_id) from public.conversion_events x
                    where x.event_name = 'checkout_started' and x.happened_at > now() - interval '7 days'
                      and x.user_id is not null and not public.fn_msg_is_test(x.user_id)
                      and not exists (select 1 from public.payments q where q.user_id = x.user_id and q.status in ('paid','confirmed') and q.created_at >= x.happened_at - interval '10 minutes')),
    'mail_queued', (select count(*) from public.mail_outbox where sent_at is null and attempts < 5),
    'mail_failed', (select count(*) from public.mail_outbox where sent_at is null and attempts >= 5))
    from public.fn_msg_students());
end $$;
revoke all on function public.kompas_admin_msg_overview() from public, anon;
grant execute on function public.kompas_admin_msg_overview() to authenticated;

-- 10. Email xatlarini oʻchirish sahifasi (xabar-ochirish.html): token boʻyicha, anon ham chaqiradi
grant execute on function public.fn_email_unsubscribe(uuid) to anon, authenticated;
