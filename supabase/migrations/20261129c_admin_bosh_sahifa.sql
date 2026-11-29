-- 2026-11-29 (asoschi): admin bosh sahifasi "Bugungi ishlar" uchun qoʻshimcha sonlar.
-- kompas_admin_msg_overview ga: new7 (oxirgi 7 kunda roʻyxatdan oʻtgan talaba), m0_done7 (7 kunda M0 ni tugatgan),
-- no_email (email tasdiqlanmagan). Test hisoblari (fn_msg_is_test) kirmaydi.
create or replace function public.kompas_admin_msg_overview()
 returns jsonb language plpgsql stable security definer
 set search_path to 'public', 'pg_temp'
as $$
begin
  perform public.fn_msg_require_admin();
  return (select jsonb_build_object(
    'students', count(*), 'tg', count(*) filter (where tg_chat is not null and not tg_blocked),
    'email_ok', count(*) filter (where email_ok), 'no_email', count(*) filter (where not email_ok),
    'consent', count(*) filter (where mkt and not optout),
    'blocked', count(*) filter (where tg_blocked) + count(*) filter (where optout),
    'new7', count(*) filter (where created_at > now() - interval '7 days'),
    'paid', count(*) filter (where paid_active),
    'm0_done7', (select count(distinct e.user_id) from public.kompas_m0_events e
                  where e.lesson = 'yakun' and e.created_at > now() - interval '7 days' and not public.fn_msg_is_test(e.user_id)),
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
