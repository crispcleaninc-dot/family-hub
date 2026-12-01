# Family Helpers

Page where Mom, Al, Dad and Grandma see appointments and grades (read-only) and sign up for rides,
school drop-offs and pickups. Helpers never see each other's names; a taken job shows
"This task has been taken. This position has been filled." Add `?admin=1` for Ciarne's admin page.

**Privacy:** this repo is public, so no family data is stored here. All data stays in the
Family Health Hub sheet (crispcleaninc). The page talks to the Health Hub Apps Script web app
(`doPost` relay, v4.6) and every request needs a helper name + PIN or the admin PIN.
