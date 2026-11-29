-- 2026-11-29 (asoschi): murojaat navbati yangilanishi.
-- 1) Yangi segment checkout_left: toʻlov sahifasini ochgan (conversion_events.checkout_started),
--    lekin buyurtma yaratmagan (payments da yozuv yoʻq). Oyna 2 soat – 7 kun, bir odamga 7 kunda bir marta.
--    Sabab: 13–29.11 da 3 haqiqiy foydalanuvchi tolov.html ni ochgan, birortasi buyurtma bermagan.
-- 2) m0_stalled va m0_done matnlari yangilandi: davom etish havolasi, "1 ta bosqich" (oy emas), dedup kaliti v2.
-- 3) 12.11 dan beri hal qilinmagan eski kartalar arxivga (status skipped), oʻchirilmaydi.
-- Matnlar amaldagi alifboda; bot yuborishda yangi alifboga oʻgiradi.

alter table public.outreach_queue drop constraint if exists outreach_queue_segment_check;
alter table public.outreach_queue add constraint outreach_queue_segment_check
  check (segment = any (array['pay_failed','checkout_left','m0_done','m0_stalled','reg_no_m0']));

create or replace function public.fn_outreach_detect()
 returns integer
 language plpgsql
 security definer
 set search_path to 'public', 'pg_temp'
as $function$
declare
  n int := 0; k int; r record; g text; v_title text; v_price text; v_num text; v_detail text; v_url text;
  v_vars jsonb; sig text := E'\n\nKompas Lab'; sig_me text := E'\n\nShohruh, Kompas Lab';
  site text := 'https://www.kompaslab.uz/';
  kb_reg   jsonb := '[["Endi qiziqyapman","new"],["Dastur tanlayapman","choose"],["Hujjat tayyorlayapman","docs"],["Boshqa","other"]]';
  kb_stall jsonb := '[["Vaqt yoʻq","time"],["Tushunarsiz joy bor","hard"],["Kerak emas ekan","no"],["Davom etaman","cont"]]';
  kb_done  jsonb := '[["Narx","price"],["Vaqt","time"],["Ishonchim komil emas","trust"],["Kerak emas","no"]]';
  kb_pay   jsonb := '[["Karta yoki SMS xatosi","card"],["Fikrimdan qaytdim","mind"],["Boshqa sabab","other"]]';
  kb_chk   jsonb := '[["Narx boʻyicha savol","price"],["Tarif tushunarsiz","plan"],["Texnik xato","bug"],["Keyinroq","later"],["Kerak emas","no"]]';
begin
  for r in
    with students as (
      select p.id as uid, p.created_at,
             coalesce(nullif(trim(p.first_name), ''), nullif(split_part(trim(coalesce(p.full_name, '')), ' ', 1), '')) as nm
        from public.profiles p
       where p.role = 'student'
         and not exists (select 1 from public.outreach_queue o where o.user_id = p.id and o.reply_key = 'no')
         -- botda /toxtat bosgan: eslatma yuborilmaydi
         and not exists (select 1 from public.tg_links t where t.user_id = p.id and not t.reminders_on)
    ),
    m0 as (
      select e.user_id, e.lab, max(e.created_at) as last_at,
             bool_or(e.lesson = 'yakun') as fin,
             (array_agg(e.lesson order by e.created_at desc) filter (where e.lesson <> 'hub'))[1] as last_lesson
        from public.kompas_m0_events e
       group by e.user_id, e.lab
    ),
    cand as (
      select 1 as pri, s.uid, s.nm, 'pay_failed'::text as seg, c.slug as lab,
             'payf:' || s.uid || ':' || to_char(now() at time zone 'Asia/Tashkent', 'YYYYMMDD') as dk,
             null::text as lesson,
             coalesce(p.kind, '') || coalesce(p.ref_no, p.order_no)::text as ref
        from students s
        join lateral (
          select p.* from public.payments p
           where p.user_id = s.uid and p.kind = 'T'
             and p.status in ('rejected', 'failed', 'pending')
             and p.created_at between now() - interval '48 hours' and now() - interval '30 minutes'
           order by p.created_at desc limit 1
        ) p on true
        join public.courses c on c.id = p.course_id
       where not exists (select 1 from public.payments q
                          where q.user_id = s.uid and q.course_id = p.course_id
                            and q.status in ('paid', 'confirmed') and q.created_at >= p.created_at)
         and not exists (select 1 from public.outreach_queue o
                          where o.user_id = s.uid and o.segment = 'pay_failed' and o.created_at > now() - interval '2 days')
      union all
      select 2, s.uid, s.nm, 'checkout_left', ce.course_slug,
             'chk:' || s.uid || ':' || to_char(now() at time zone 'Asia/Tashkent', 'YYYYMMDD'),
             null, null
        from students s
        join lateral (
          select x.course_slug, x.happened_at from public.conversion_events x
           where x.user_id = s.uid and x.event_name = 'checkout_started'
             and x.happened_at between now() - interval '7 days' and now() - interval '2 hours'
           order by x.happened_at desc limit 1
        ) ce on true
       where not exists (select 1 from public.payments p
                          where p.user_id = s.uid and p.created_at >= ce.happened_at - interval '10 minutes')
         and not exists (select 1 from public.outreach_queue o
                          where o.user_id = s.uid and o.segment = 'checkout_left' and o.created_at > now() - interval '7 days')
      union all
      select 3, s.uid, s.nm, 'm0_done', m.lab, 'm0done2:' || s.uid || ':' || m.lab, null, null
        from students s
        join m0 m on m.user_id = s.uid
        join public.courses c on c.slug = m.lab and c.on_sale
       where m.fin and m.last_at < now() - interval '24 hours' and m.last_at > now() - interval '21 days'
      union all
      select 4, s.uid, s.nm, 'm0_stalled', m.lab, 'stall2:' || s.uid || ':' || m.lab, m.last_lesson, null
        from students s
        join m0 m on m.user_id = s.uid
       where not m.fin
         and m.last_at < now() - interval '3 days' and m.last_at > now() - interval '14 days'
         and not exists (select 1 from m0 m2 where m2.user_id = s.uid and m2.last_at > m.last_at)
      union all
      select 5, s.uid, s.nm, 'reg_no_m0', null, 'reg:' || s.uid, null, null
        from students s
       where s.created_at < now() - interval '24 hours' and s.created_at > now() - interval '7 days'
         and not exists (select 1 from public.kompas_m0_events e where e.user_id = s.uid)
         and not exists (select 1 from public.payments p where p.user_id = s.uid)
    )
    select distinct on (cand.uid) cand.*
      from cand
     where not exists (select 1 from public.outreach_queue o where o.dedup_key = cand.dk)
       and (cand.seg in ('pay_failed', 'checkout_left') or (
             not exists (select 1 from public.enrollments e
                          where e.user_id = cand.uid and e.payment_status in ('paid', 'partial')
                            and (e.expires_at is null or e.expires_at > now()))
         and not exists (select 1 from public.outreach_queue o
                          where o.user_id = cand.uid and o.created_at > now() - interval '7 days')))
       and (cand.seg <> 'checkout_left' or not exists (
             select 1 from public.enrollments e
              where e.user_id = cand.uid and e.payment_status in ('paid', 'partial')
                and (e.expires_at is null or e.expires_at > now())))
     order by cand.uid, cand.pri
  loop
    g := case when r.nm is null then 'Salom!' else 'Salom, ' || r.nm || '!' end;
    v_title := null; v_price := null; v_detail := null; v_url := null;
    if r.lab is not null then
      select c.title, public.fn_tg_som(c.price_monthly) into v_title, v_price from public.courses c where c.slug = r.lab;
    end if;
    v_title := coalesce(v_title, r.lab);

    if r.seg = 'pay_failed' then
      v_detail := 'toʻlov ' || coalesce(r.ref, '—');
      v_vars := jsonb_build_array(
        jsonb_build_object('t', g || E'\n' || v_title || ' uchun toʻlov oxirigacha oʻtmaganga oʻxshaydi. Click xato berdimi? Shu yerga yozing, bugun ichida qarab beramiz.' || sig, 'kb', kb_pay),
        jsonb_build_object('t', g || E'\n' || v_title || ' toʻlovi yakunlanmadi. Qaysi joyda toʻxtadi? Tugmani bosing yoki bir ogʻiz yozing.' || sig, 'kb', kb_pay));
    elsif r.seg = 'checkout_left' then
      v_detail := 'toʻlov sahifasi ochilgan, buyurtma yoʻq';
      v_url := site || r.lab || '-narxlar.html';
      v_vars := jsonb_build_array(
        jsonb_build_object('t', g || E'\n' || v_title || ' uchun toʻlov sahifasini ochgansiz, lekin buyurtma berilmagan. Qaysi joyda toʻxtadingiz? Tugmani bosing, oʻzim koʻrib chiqaman.' || sig_me, 'kb', kb_chk),
        jsonb_build_object('t', g || E'\n' || v_title || ': tarif tanlash sahifasida qolib ketgansiz. "1 ta bosqich" bitta bosqichni 30 kunga ochadi, "Toʻliq dastur" hamma modullarni 6 oyga. Farqi shu yerda: ' || v_url || E'\n' || 'Savolingiz boʻlsa, shu xabarga javob yozing.' || sig, 'kb', kb_chk));
    elsif r.seg = 'm0_done' then
      v_detail := 'M0 tugagan';
      v_url := site || r.lab || '-narxlar.html';
      v_vars := jsonb_build_array(
        jsonb_build_object('t', g || E'\n' || v_title || ' M0 ni tugatdingiz. Sizning ariza paketingiz uchun keyingi qadam 1-bosqich modullari: ' || coalesce(v_price, '—') || ' / 1 ta bosqich. Sizni nima toʻxtatyapti?' || sig, 'kb', kb_done),
        jsonb_build_object('t', g || E'\n' || v_title || ' M0 tugadi. 1-bosqichda nima borligi shu yerda: ' || v_url || E'\n' || 'Boshlashga nima yetishmayapti? Tugmani bosing yoki oʻzingiz yozing.' || sig, 'kb', kb_done));
    elsif r.seg = 'm0_stalled' then
      v_num := nullif(regexp_replace(coalesce(r.lesson, ''), '\D', '', 'g'), '');
      v_detail := case when v_num is null then 'faqat M0 bosh sahifasi' else 'M0, ' || v_num || '-dars' end;
      v_url := site || r.lab || '-m0' || case when v_num is null then '' else '-' || v_num end || '.html';
      v_vars := jsonb_build_array(
        jsonb_build_object('t', g || E'\n' ||
          case when v_num is null
               then v_title || ' M0 ni ochgansiz, birinchi dars sizni kutib turibdi.'
               else v_title || ' M0 ning ' || v_num || '-darsi siz toʻxtagan joyda ochiq turibdi.' end
          || case when coalesce(v_num, '1') = '1' then ' Uni tugatganlarning koʻpi bir necha daqiqa sarflagan.' else '' end
          || E'\n' || 'Davom etish: ' || v_url || sig, 'kb', kb_stall),
        jsonb_build_object('t', g || E'\n' || v_title || ' M0 dagi qaysi joy qiyin boʻldi? Tugmani bosing, darsni tuzatamiz.' || sig, 'kb', kb_stall));
    else
      v_detail := 'roʻyxatdan oʻtgan: ' || (select to_char(pp.created_at at time zone 'Asia/Tashkent', 'DD.MM') from public.profiles pp where pp.id = r.uid);
      v_vars := jsonb_build_array(
        jsonb_build_object('t', g || E'\n' || 'Kompas Labda roʻyxatdan oʻtganingizni koʻrdik. Bitta savol: xorijda oʻqish boʻyicha hozir qaysi joydasiz?' || E'\n\n' || 'Kompas sizga toʻgʻri kelmasa, ochiq aytamiz.' || sig, 'kb', kb_reg),
        jsonb_build_object('t', g || E'\n' || 'Kompas Labda hisob ochibsiz, lekin hali birorta dasturni boshlamagansiz. Qayerda turibsiz? Tugmalardan birini bosing, keyingi qadamni aytamiz.' || sig, 'kb', kb_reg));
    end if;

    insert into public.outreach_queue(user_id, segment, lab, ctx, variants, dedup_key)
    values (r.uid, r.seg, r.lab,
            jsonb_build_object('lab_title', v_title, 'detail', v_detail),
            v_vars, r.dk)
    on conflict (dedup_key) do nothing;
    get diagnostics k = row_count;
    n := n + k;
  end loop;
  return n;
end $function$;

-- Eski kartalar arxivga: 7 kundan eski, hal qilinmagan. Oʻchirilmaydi.
update public.outreach_queue
   set status = 'skipped', decided_at = now(), last_error = 'arxiv 2026-11-29: eski matn, 7 kundan eski karta'
 where status in ('carded', 'new') and created_at < now() - interval '7 days';
