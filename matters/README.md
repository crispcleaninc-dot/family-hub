# MatterMind 2.0
Private, installable app for personal matters: step-by-step plans, links, due and expiry dates, follow-ups, and pop-up alerts.

- `index.html` is the original MatterMind screen file, kept whole. `app2.js` / `app2.css` add sign-in, offline use, Today, Steps and alerts.
- `server/` is a copy of the Apps Script project ("matter assistant documents"). `Index.html` (v1.4) stays in that project as a backup.
- No personal data, email address, PIN or key is in this repo. Records stay in the owner's Google Sheet and Drive.
- Alerts use standard Web Push with an empty message; the words are fetched from the owner's own server.
- Chats update it by dropping a JSON file in the private Drive folder "MatterMind Inbox" (format: `applyUpdate_` in `server/Upgrade.gs`).
