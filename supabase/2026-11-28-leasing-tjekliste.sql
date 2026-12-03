-- To-do-liste til aflevering af leasingbil på mail (findbilplejere.dk/leasing).
-- Ny type i nyhedsbrev.interesser: 'leasing' = send tjeklisten én gang.
-- Gen-tilmelding lægger nye typer oven i de gamle (fjerner ikke fx 'saesontips').
alter table public.nyhedsbrev add column if not exists leasing_sendt_at timestamptz;

create or replace function public.tilmeld_nyhedsbrev(p_email text, p_postnummer text, p_interesser text[], p_samtykke_tekst text, p_samtykke_version text, p_kilde text)
returns void language plpgsql security definer set search_path = public as $$
declare v_int text[];
begin
  select coalesce(array_agg(distinct i), '{}') into v_int from unnest(p_interesser) i where i in ('saesontips','tilbud','leasing');
  if cardinality(v_int) = 0 then raise exception 'Vaelg mindst en type mail'; end if;
  if p_samtykke_tekst is null or length(p_samtykke_tekst) < 20 then raise exception 'Samtykke mangler'; end if;
  insert into public.nyhedsbrev (email, postnummer, interesser, samtykke_tekst, samtykke_version, kilde)
  values (lower(trim(p_email)), left(nullif(trim(p_postnummer), ''), 10), v_int, left(p_samtykke_tekst, 1000), left(p_samtykke_version, 40), left(p_kilde, 80))
  on conflict ((lower(email))) do update
    set interesser = (select array_agg(distinct x) from unnest(
          case when nyhedsbrev.afmeldt_at is null then nyhedsbrev.interesser else '{}'::text[] end || excluded.interesser) x),
        samtykke_tekst = left(excluded.samtykke_tekst || ' || tidligere: ' || nyhedsbrev.samtykke_tekst, 1000),
        samtykke_version = excluded.samtykke_version,
        kilde = excluded.kilde,
        postnummer = coalesce(excluded.postnummer, nyhedsbrev.postnummer),
        tilmeldt_at = now(),
        afmeldt_at = null,
        leasing_sendt_at = case when 'leasing' = any(excluded.interesser) then null else nyhedsbrev.leasing_sendt_at end,
        sendt_til_brevo_at = null;
end $$;
