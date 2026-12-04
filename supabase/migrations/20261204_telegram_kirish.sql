-- 2026-12-04: Telegram orqali roʻyxatdan oʻtish (Edge Function tg-login).
-- Telegram hisoblarida email soxta: tg<ID>@tg.kompaslab.uz. Unga xat yuborilmaydi:
--   1) mail_outbox ga bunday manzil yozilmaydi (trigger qatorni tashlab yuboradi);
--   2) Xabarlar panelida bunday hisob "emaili yoʻq" deb koʻrinadi (fn_msg_students.email_ok = false),
--      xabar Telegram orqali boradi (tg_links tg-login da yoziladi).

create or replace function public.fn_is_tg_email(p_email text)
returns boolean language sql immutable as $$
  select coalesce(lower(p_email) like '%@tg.kompaslab.uz', false);
$$;

create or replace function public.fn_mail_skip_tg()
returns trigger language plpgsql set search_path to 'public', 'pg_temp' as $$
begin
  if public.fn_is_tg_email(NEW.email) then return null; end if;
  return NEW;
end $$;

drop trigger if exists trg_mail_skip_tg on public.mail_outbox;
create trigger trg_mail_skip_tg before insert on public.mail_outbox
  for each row execute function public.fn_mail_skip_tg();

create or replace function public.fn_msg_students()
 returns table(uid uuid, nm text, full_name text, email text, email_ok boolean, phone text, created_at timestamp with time zone, tg_chat bigint, tg_user text, tg_blocked boolean, tg_rem boolean, mkt boolean, optout boolean, said_no boolean, m0_lab text, m0_fin boolean, m0_last timestamp with time zone, m0_lesson text, chk_at timestamp with time zone, chk_lab text, paid_active boolean)
 language sql stable security definer
 set search_path to 'public', 'pg_temp'
as $function$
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
         p.full_name, u.email, u.email_confirmed_at is not null and not public.fn_is_tg_email(u.email), p.phone, p.created_at,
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
$function$;
