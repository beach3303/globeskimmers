-- Silver Seal links (founder, 2026-12-01: "if they click the link and if they claim the handle and if they sign up,
-- they can get the silver seal... for free then we send them an email"). A Seal set aside for someone rides the
-- same /m/<code> rails as a texted postcard or an invite: one message_links row of kind 'seal', made only from the
-- founder's Seal desk (sender_id = the admin), the ink and a label in meta. Claiming it in the app seals the
-- claimer's @username ('silver' by default) and sends the letter. Nothing else changes: claims are counted in
-- message_link_claims as before, and the daily prune removes expired links.
alter table api.message_links drop constraint if exists message_links_kind_check;
alter table api.message_links add constraint message_links_kind_check check (kind in ('postcard', 'telegram', 'invite', 'seal'));

notify pgrst, 'reload schema';
