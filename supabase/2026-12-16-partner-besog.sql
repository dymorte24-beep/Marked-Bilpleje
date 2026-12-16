-- Værksted-partnerpilot: tæller besøg på /partner/<navn>/ (qr = kom via QR-linket /v/<navn>)
create table if not exists public.partner_besog (
  id bigserial primary key,
  partner text not null check (char_length(partner) <= 60),
  qr boolean not null default false,
  created_at timestamptz not null default now()
);
alter table public.partner_besog enable row level security;
drop policy if exists "Alle kan logge et partnerbesoeg" on public.partner_besog;
create policy "Alle kan logge et partnerbesoeg" on public.partner_besog for insert to anon, authenticated with check (true);
drop policy if exists "Admin kan laese partnerbesoeg" on public.partner_besog;
create policy "Admin kan laese partnerbesoeg" on public.partner_besog for select to authenticated using (is_admin());
grant insert on public.partner_besog to anon, authenticated;
grant usage, select on sequence public.partner_besog_id_seq to anon, authenticated;
