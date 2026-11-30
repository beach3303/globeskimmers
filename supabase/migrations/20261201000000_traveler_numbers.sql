-- Traveler numbers (founder, 2026-11-30: "I'm down with the rarity plan"). A verified stamp carries the
-- member's place in line at that place: the 1st traveler to stamp Lake Holon, the 12th, the 37th. The number
-- is assigned by the database when a verified stamp is made (or when a self-declared one becomes verified),
-- never changes, and a member keeps one number per place however many times they stamp it. Only verified
-- stamps count (gps, photo_loc, photo_ai): a number says "really there", or it says nothing. The App Review
-- demo account never takes a number. Existing stamps are numbered by the date of each member's first verified
-- stamp at the place, so the founding members get the low numbers. Numbers only, never names.

alter table api.passport_stamps add column if not exists place_key text;
alter table api.passport_stamps add column if not exists traveler_no integer;
create index if not exists passport_stamps_place_key_idx on api.passport_stamps (place_key) where traveler_no is not null;

-- Accounts that never take a number (the demo account; add a test account here, never a member).
create table if not exists api.traveler_no_excluded (
  user_id uuid primary key,
  note    text
);
alter table api.traveler_no_excluded enable row level security;
revoke all privileges on api.traveler_no_excluded from anon, authenticated;
grant select, insert, update, delete on api.traveler_no_excluded to service_role;
insert into api.traveler_no_excluded (user_id, note)
  select id, 'App Review demo account' from auth.users where email = 'appreview@globeskimmers.io'
  on conflict (user_id) do nothing;

-- What "the same place" means: a database row's id when the stamp has one (wikidata:, wv:, icon:, curated:,
-- auto:, film:, secret:), the airport code or country code for those stamps, and country + city + name for a
-- photo visit or any other stamp the app keyed itself (Erika's "White Beach" in Boracay is one place however
-- it was stamped). Same prefixes as isRowId in src/lib/stampArt.js.
create or replace function api.pp_place_key(p_kind text, p_entity_id text, p_name text, p_city text, p_country text)
returns text
language sql
immutable
as $$
  select case
    when coalesce(p_entity_id, '') ~ '^(wikidata|wv|icon|curated|auto|film|secret):' then p_entity_id
    when p_kind = 'airport' then 'airport:' || lower(coalesce(nullif(p_entity_id, ''), p_name, ''))
    when p_kind = 'country' then 'country:' || lower(coalesce(nullif(p_entity_id, ''), p_name, ''))
    else 'place:' || lower(coalesce(p_country, ''))
         || ':' || trim(both '-' from regexp_replace(lower(coalesce(p_city, '')), '[^a-z0-9]+', '-', 'g'))
         || ':' || trim(both '-' from regexp_replace(lower(coalesce(p_name, '')), '[^a-z0-9]+', '-', 'g'))
  end
$$;

-- Assigns the key, and the number when the stamp is verified: the member's existing number at this place if
-- they have one, else the next in line (serialised per place with an advisory lock).
create or replace function api.pp_assign_traveler_no()
returns trigger
language plpgsql
as $$
declare
  v_existing integer;
  v_max integer;
begin
  if new.place_key is null then
    new.place_key := api.pp_place_key(new.kind, new.entity_id, new.name, new.city, new.country);
  end if;
  if new.traveler_no is null
     and new.verified in ('gps', 'photo_loc', 'photo_ai')
     and not exists (select 1 from api.traveler_no_excluded x where x.user_id = new.user_id) then
    select s.traveler_no into v_existing
      from api.passport_stamps s
     where s.user_id = new.user_id and s.place_key = new.place_key and s.traveler_no is not null and s.id is distinct from new.id
     limit 1;
    if v_existing is not null then
      new.traveler_no := v_existing;
    else
      perform pg_advisory_xact_lock(hashtext(new.place_key));
      select coalesce(max(s.traveler_no), 0) into v_max from api.passport_stamps s where s.place_key = new.place_key;
      new.traveler_no := v_max + 1;
    end if;
  end if;
  return new;
end
$$;

drop trigger if exists passport_stamps_traveler_no on api.passport_stamps;
create trigger passport_stamps_traveler_no
  before insert or update of verified on api.passport_stamps
  for each row execute function api.pp_assign_traveler_no();

-- Backfill: every stamp gets its key; verified stamps are numbered by the date of each member's first
-- verified stamp at the place.
update api.passport_stamps
   set place_key = api.pp_place_key(kind, entity_id, name, city, country)
 where place_key is null;

with firsts as (
  select s.place_key, s.user_id, min(s.created_at) as first_at
    from api.passport_stamps s
   where s.verified in ('gps', 'photo_loc', 'photo_ai')
     and s.place_key is not null
     and not exists (select 1 from api.traveler_no_excluded x where x.user_id = s.user_id)
   group by s.place_key, s.user_id
), ranked as (
  select place_key, user_id, row_number() over (partition by place_key order by first_at, user_id) as n
    from firsts
)
update api.passport_stamps s
   set traveler_no = r.n
  from ranked r
 where s.place_key = r.place_key and s.user_id = r.user_id and s.traveler_no is null;

-- How many members hold a number at each place (the worker asks for a passport's places, or the places near
-- a member). Service role only: the app never reads this table directly.
create or replace function api.pp_place_travelers(p_keys text[])
returns table (place_key text, travelers integer)
language sql
stable
security definer
set search_path = api, public
as $$
  select s.place_key, count(distinct s.user_id)::integer as travelers
    from api.passport_stamps s
   where s.place_key = any (p_keys) and s.traveler_no is not null
   group by s.place_key
$$;
revoke all on function api.pp_place_travelers(text[]) from public, anon, authenticated;
grant execute on function api.pp_place_travelers(text[]) to service_role;

notify pgrst, 'reload schema';
