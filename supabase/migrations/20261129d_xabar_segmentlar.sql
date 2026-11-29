-- Xabarlar → Yuborish: Foydalanuvchilar boʻlimidagi filtrlar bilan bir xil segmentlar (2026-11-29, asoschi)
-- Yangi: subs, free, hot (M0 >= 60%), idle (M0 ochmagan, 3 kundan eski), soon (obuna 7 kunda tugaydi), expired.
-- soon/expired: oxirgi 7 kunda avtomatik obuna eslatmasi (mail_outbox kind expiry_*) olganlar oʻtkaziladi.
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
       when p_segment in ('paid','subs') then s.paid_active
       when p_segment = 'free' then not s.paid_active
       when p_segment = 'hot' then not s.paid_active and exists (
            select 1 from public.kompas_user_state k where k.user_id = s.uid and k.key like 'kompas\_%\_m0\_v1'
               and coalesce((k.value->>'xp')::numeric, 0) >= 150)  -- 60% x 250 XP
       when p_segment = 'idle' then not s.paid_active and s.m0_lab is null and s.created_at < now() - interval '3 days'
            and not exists (select 1 from public.kompas_user_state k where k.user_id = s.uid and k.key like 'kompas\_%\_m0\_v1')
       when p_segment = 'soon' then s.paid_active and exists (
            select 1 from public.enrollments e where e.user_id = s.uid and e.payment_status::text in ('paid','partial','confirmed')
               and e.frozen_at is null and e.expires_at > now() and e.expires_at <= now() + interval '7 days')
       when p_segment = 'expired' then not s.paid_active and exists (
            select 1 from public.enrollments e where e.user_id = s.uid and e.payment_status::text in ('paid','partial','confirmed')
               and e.expires_at <= now())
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
                       and br.sent_at > now() - interval '14 days')) as seg_cap,
      (p_segment in ('soon','expired') and exists (select 1 from public.mail_outbox mo where mo.user_id = seg.uid
                       and mo.kind like 'expiry\_%' and mo.created_at > now() - interval '7 days')) as auto_got
    from seg
  )
  select coalesce(jsonb_agg(jsonb_build_object(
      'user_id', d.uid, 'name', coalesce(d.full_name, d.nm, d.email), 'email', d.email, 'phone', d.phone,
      'tg', d.tg_chat is not null and not d.tg_blocked, 'tg_user', d.tg_user,
      'channel', case when p_channel = 'telegram' then 'telegram' when p_channel = 'email' then 'email'
                      when d.tg_ok then 'telegram' else 'email' end,
      'skip', case
         when d.said_no then 'Kerak emas degan'
         when d.auto_got then 'Avtomatik obuna eslatmasini olgan'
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
