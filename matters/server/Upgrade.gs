/**
 * MATTERMIND AI — Upgrade.gs  v2.0.0
 * Private sign-in + app relay, step plans, dates, alert engine, phone/computer push, chat inbox.
 *
 * ONE-TIME: run setupUpgrade() from the editor, then deploy a new version on the same deployment.
 *
 * No email address, PIN, token or personal record is stored in this file.
 * Sign-in codes go only to the "reminderEmail" saved in the Settings sheet.
 */
const MM2 = Object.freeze({
  APP_URL:       'https://crispcleaninc-dot.github.io/family-hub/matters/',
  INBOX_FOLDER:  'MatterMind Inbox',
  SESSION_DAYS:  180,
  CODE_MINUTES:  10,
  QUIET_FROM:    21,
  QUIET_TO:      8,
  DUE_STAGES:    [7, 3, 1, 0],
  EXPIRE_STAGES: [30, 14, 7, 3, 1, 0],
  STALE:         { High: 5, Normal: 10, Low: 21 },
  TARGET:        { High: 2, Normal: 5, Low: 10 }
});

const EXTRA_FIELDS_ = {
  Matters: ['key','dueKind','expiresOn','followUpDate','waitingOn','isPrivate','chatUrl','staleDays'],
  Tasks:   ['key','stepNo','dueKind','instructions','linkUrl','linkLabel','phone','waitingOn','expiresOn','snoozeUntil']
};

// Everything the app may ask the server to do. Anything not listed is refused.
const API_ = {
  read: ['getBootstrap','getMatterBundle','getToday','getBackendDiagnostics','getClaudeModelOptions','getIssueDetail',
         'getRequirementStats','exportRequirementsChecklist','findExistingDatabases','listDevices','getMindClear','getNotifyPrefs','getPushKey'],
  write: ['saveMatter','deleteMatter','archiveMatter','restoreMatter','saveSection','deleteSection','saveTask','setTaskStatus',
          'deleteTask','uploadFile','addLinkedDocument','deleteDocument','moveDocument','resolveIssue','dismissIssue',
          'reactivateIssue','markRequirementComplete','saveEmailWatch','deleteEmailWatch','saveSettings','clearAnthropicKey',
          'useDatabase','installReminderEngine','snoozeTask','addMatterNote','setFollowUp','dismissAlert','saveMindClear',
          'saveNotifyPrefs','savePush','revokeDevice','syncNow'],
  slow: ['analyzeDocument','analyzeMatter','askMatterAI','scanGmailForMatter','analyzeGmailForMatter','createAiGmailDraft',
         'scanWatchedEmails','importEmailToMatter','repairClaudeConnection','testClaudeConnection','sendTestReminder','sendTestPush']
};

// ---------- ONE-TIME SETUP ----------
function setupUpgrade() {
  ensureDatabase_();
  repairSectionDates_();
  const email = getSetting_('reminderEmail');
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) {
    const fixed = email.replace(/2?gmail\.com$/, '@gmail.com'); // the saved address had a 2 where the @ belongs
    if (/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(fixed)) setSetting_('reminderEmail', fixed);
  }
  inboxFolder_();
  vapid_();
  ensureReminderTrigger_();
  ensureAlertTrigger_();
  applyInbox_();
  ensureDates_();
  const out = { reminderEmailLooksRight: /@/.test(getSetting_('reminderEmail')), triggers: ScriptApp.getProjectTriggers().map(function (t) { return t.getHandlerFunction(); }) };
  Logger.log(JSON.stringify(out));
  return out;
}

function ensureAlertTrigger_() {
  const on = ScriptApp.getProjectTriggers().some(function (t) { return t.getHandlerFunction() === 'runAlertEngine'; });
  if (!on) ScriptApp.newTrigger('runAlertEngine').timeBased().everyHours(1).create();
}

// v1.3 slid two columns into Sections, which left old timestamps under issueStatus/issueLogic.
function repairSectionDates_() {
  getRows_('Sections').forEach(function (s) {
    if (/^\d{4}-\d{2}-\d{2}/.test(s.issueStatus) && !s.createdAt) {
      updateRow_('Sections', s.id, { createdAt: s.issueStatus, updatedAt: s.issueLogic, issueStatus: 'active', issueLogic: '' });
    }
  });
}

// ---------- RELAY ----------
function doPost(e) {
  var out;
  try { out = route_(JSON.parse((e && e.postData && e.postData.contents) || '{}')); }
  catch (err) { out = { ok: false, error: String((err && err.message) || err).slice(0, 600) }; }
  return ContentService.createTextOutput(JSON.stringify(out)).setMimeType(ContentService.MimeType.JSON);
}

function route_(q) {
  if (q.a === 'code')   return requestCode_();
  if (q.a === 'verify') return verifyCode_(String(q.code || ''), clean_(q.label).slice(0, 60));
  if (q.a === 'pull')   return pullAlerts_(String(q.t || ''));
  if (q.a !== 'call')   return { ok: false, error: 'Unknown request.' };

  const dev = deviceFor_(String(q.t || ''), 'tokenHash');
  if (!dev) return { ok: false, signin: true, error: 'Please sign in again.' };
  const fn = String(q.fn || ''), args = Array.isArray(q.args) ? q.args : [];
  const isRead = API_.read.indexOf(fn) >= 0, isWrite = API_.write.indexOf(fn) >= 0, isSlow = API_.slow.indexOf(fn) >= 0;
  if (!isRead && !isWrite && !isSlow) return { ok: false, error: 'Not allowed: ' + fn };
  if (fn === 'savePush' || fn === 'revokeDevice' || fn === 'sendTestPush' || fn === 'listDevices') args.push(dev.id);
  const f = globalThis[fn];
  if (typeof f !== 'function') return { ok: false, error: 'Missing function: ' + fn };
  if (!isWrite) return { ok: true, r: f.apply(null, args) };
  return withLock_(function () { return { ok: true, r: f.apply(null, args) }; });
}

function withLock_(fn) {
  const lock = LockService.getScriptLock();
  lock.waitLock(25000);
  try { const r = fn(); SpreadsheetApp.flush(); return r; } finally { lock.releaseLock(); }
}

// ---------- SIGN-IN ----------
function hash_(s) {
  return Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, String(s), Utilities.Charset.UTF_8)
    .map(function (b) { return ('0' + (b & 255).toString(16)).slice(-2); }).join('');
}
function secret_() { return hash_(Utilities.getUuid() + Utilities.getUuid() + Date.now()) + Utilities.getUuid().replace(/-/g, ''); }

function requestCode_() {
  return withLock_(function () {
    const p = PropertiesService.getScriptProperties(), now = Date.now();
    const to = getSetting_('reminderEmail');
    if (!/@/.test(to)) throw new Error('No sign-in email is set up yet.');
    const last = Number(p.getProperty('CODE_AT') || 0);
    if (now - last < 45000) throw new Error('A code was just sent. Check your email, or try again in a minute.');
    const day = today_(), used = JSON.parse(p.getProperty('CODE_DAY') || '{}');
    const n = used.d === day ? used.n : 0;
    if (n >= 12) throw new Error('Too many codes today. Try again tomorrow.');
    const code = String(parseInt(hash_(secret_()).slice(0, 12), 16) % 1000000).padStart(6, '0');
    p.setProperties({ CODE_HASH: hash_(code), CODE_AT: String(now), CODE_TRIES: '0', CODE_DAY: JSON.stringify({ d: day, n: n + 1 }) });
    sendCodeEmail_(to, code);
    return { ok: true, to: to.replace(/^(.{2}).*(@.*)$/, '$1•••$2') };
  });
}

function verifyCode_(code, label) {
  return withLock_(function () {
    const p = PropertiesService.getScriptProperties();
    const h = p.getProperty('CODE_HASH'), at = Number(p.getProperty('CODE_AT') || 0), tries = Number(p.getProperty('CODE_TRIES') || 0);
    if (!h || Date.now() - at > MM2.CODE_MINUTES * 60000) throw new Error('That code has expired. Ask for a new one.');
    if (tries >= 5) { p.deleteProperty('CODE_HASH'); throw new Error('Too many wrong tries. Ask for a new code.'); }
    if (hash_(code.replace(/\D/g, '')) !== h) { p.setProperty('CODE_TRIES', String(tries + 1)); throw new Error('That code does not match. Check the newest email.'); }
    p.deleteProperty('CODE_HASH');
    const token = secret_(), push = secret_(), now = isoNow_();
    appendRow_('Devices', {
      id: makeId_('DEV'), label: label || 'Device', tokenHash: hash_(token), pushHash: hash_(push), endpoint: '',
      createdAt: now, lastSeenAt: now, pulledAt: now, revoked: '',
      expiresAt: Utilities.formatDate(new Date(Date.now() + MM2.SESSION_DAYS * 86400000), Session.getScriptTimeZone(), "yyyy-MM-dd'T'HH:mm:ss")
    });
    return { ok: true, token: token, push: push };
  });
}

// pushHash tokens can only read alert text; tokenHash tokens can use the app.
function deviceFor_(token, field) {
  if (token.length < 60) return null;
  const h = hash_(token), now = isoNow_();
  const d = getRows_('Devices').find(function (x) { return x[field] === h && !x.revoked && x.expiresAt > now; }) || null;
  if (d && field === 'tokenHash' && d.lastSeenAt.slice(0, 10) !== now.slice(0, 10)) updateRow_('Devices', d.id, { lastSeenAt: now });
  return d;
}

function listDevices(devId) {
  return getRows_('Devices').filter(function (d) { return !d.revoked; }).map(function (d) {
    return { id: d.id, label: d.label, createdAt: d.createdAt, lastSeenAt: d.lastSeenAt, alerts: !!d.endpoint, mine: d.id === devId };
  });
}
function revokeDevice(id, devId) {
  updateRow_('Devices', id || devId, { revoked: isoNow_(), endpoint: '' });
  return { ok: true };
}

function sendCodeEmail_(to, code) {
  const f = 'font-family:Arial,Helvetica,sans-serif;';
  const html = [
    '<!doctype html><html><body style="margin:0;background:#eef2f7">',
    '<div style="', f, 'font-size:12px;color:#667085;text-align:center;padding:10px">Your MatterMind one-time passcode</div>',
    '<table role="presentation" align="center" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:#fff;border:1px solid #e4e7ec">',
    '<tr><td style="', f, 'padding:18px 26px;font-size:20px;font-weight:700;color:#101828">MatterMind</td>',
    '<td align="right" style="', f, 'padding:18px 26px;font-size:14px"><a href="', MM2.APP_URL, '" style="color:#3538cd">Sign in</a></td></tr>',
    '<tr><td colspan="2" style="', f, 'background:#101828;color:#fff;padding:20px 26px;font-size:22px;font-weight:700">Your one-time passcode</td></tr>',
    '<tr><td colspan="2" style="', f, 'padding:26px;font-size:16px;line-height:1.6;color:#344054">Hello,<br><br>Use this code to finish signing in to MatterMind:',
    '<div style="font-size:34px;font-weight:700;letter-spacing:8px;color:#101828;margin:18px 0">', code, '</div>',
    'It expires in ', MM2.CODE_MINUTES, ' minutes and works once.<br><br>',
    '<b>Didn\'t ask for this?</b> Don\'t share the code with anyone. Nobody can open your matters without it.<br><br>MatterMind</td></tr>',
    '<tr><td colspan="2" style="', f, 'padding:16px 26px;background:#f8fafc;font-size:12px;color:#667085;line-height:1.5">This is an automatic security message from your private MatterMind app. Please don\'t reply to it.</td></tr>',
    '</table></body></html>'].join('');
  MailApp.sendEmail({ to: to, subject: 'Your MatterMind passcode', name: 'MatterMind', htmlBody: html,
    body: 'Your MatterMind one-time passcode is ' + code + '. It expires in ' + MM2.CODE_MINUTES + ' minutes. If you did not ask for it, ignore this email.' });
}

// ---------- EXTRA FIELDS ----------
function extrasFrom_(table, data) {
  const out = {};
  EXTRA_FIELDS_[table].forEach(function (k) {
    if (!data || typeof data[k] === 'undefined') return;
    var v = data[k];
    if (DATE_ONLY_[k]) v = cleanDate_(v);
    else if (k === 'linkUrl' || k === 'chatUrl') v = /^https:\/\//i.test(clean_(v)) ? clean_(v) : '';
    else if (k === 'isPrivate') v = (v === true || /^(yes|true|1)$/i.test(clean_(v))) ? 'yes' : '';
    else if (k === 'instructions') v = Array.isArray(v) ? v.map(clean_).filter(Boolean).join('\n') : clean_(v);
    else v = clean_(v);
    out[k] = v;
  });
  return out;
}
function saveExtras_(table, id, data) {
  const x = extrasFrom_(table, data);
  return Object.keys(x).length ? updateRow_(table, id, x) : null;
}

// ---------- DATES: nothing sits without one ----------
function plusDays_(n, from) {
  const d = new Date((from || today_()) + 'T12:00:00');
  d.setDate(d.getDate() + n);
  return Utilities.formatDate(d, Session.getScriptTimeZone(), 'yyyy-MM-dd');
}
function dayDiff_(s) { // days from today to s
  return Math.round((new Date(s + 'T12:00:00') - new Date(today_() + 'T12:00:00')) / 86400000);
}
function isOpenMatter_(m) { return m && ['Completed', 'Archived'].indexOf(m.status) < 0; }
function stepSort_(a, b) {
  return (Number(a.stepNo) || 999) - (Number(b.stepNo) || 999) || (a.dueDate || '9999').localeCompare(b.dueDate || '9999') || a.createdAt.localeCompare(b.createdAt);
}

/** Gives every open step and matter a date. Dates filled in here are marked "Target", never "Deadline". */
function ensureDates_() {
  const tasks = getRows_('Tasks');
  var n = 0;
  getRows_('Matters').filter(isOpenMatter_).forEach(function (m) {
    var prev = '', lastDue = '';
    tasks.filter(function (t) { return t.matterId === m.id && t.status !== 'Completed'; }).sort(stepSort_).forEach(function (t) {
      const gap = MM2.TARGET[t.priority] || MM2.TARGET.Normal;
      if (!t.dueDate) {
        t.dueDate = plusDays_(gap, prev && prev > today_() ? prev : today_());
        updateRow_('Tasks', t.id, { dueDate: t.dueDate, dueKind: 'Target' });
        n++;
      }
      prev = t.dueDate;
      if (t.dueDate > lastDue) lastDue = t.dueDate;
    });
    if (!m.dueDate) { updateRow_('Matters', m.id, { dueDate: lastDue > today_() ? lastDue : plusDays_(30), dueKind: 'Target' }); n++; }
  });
  return n;
}

// ---------- TODAY ----------
function lastTouch_() { // newest real activity per matter (alerts and reminder emails don't count)
  const out = {};
  getRows_('ActivityLog').forEach(function (a) {
    if (!a.matterId || /^(REMINDER_SENT|ALERT)$/.test(a.action)) return;
    if (!out[a.matterId] || a.createdAt > out[a.matterId]) out[a.matterId] = a.createdAt;
  });
  return out;
}

function getToday() {
  const touch = lastTouch_(), tasks = getRows_('Tasks'), today = today_();
  const matters = getRows_('Matters').filter(isOpenMatter_).map(function (m) {
    const mine = tasks.filter(function (t) { return t.matterId === m.id; }).sort(stepSort_);
    const open = mine.filter(function (t) { return t.status !== 'Completed'; });
    const next = open.filter(function (t) { return t.status !== 'Waiting'; })[0] || open[0] || null;
    const last = (touch[m.id] || m.updatedAt || m.createdAt || '').slice(0, 10);
    const quiet = last ? -dayDiff_(last) : 0;
    return {
      id: m.id, title: m.title, category: m.category, status: m.status, priority: m.priority || 'Normal', agency: m.agency, referenceNo: m.referenceNo,
      dueDate: m.dueDate, dueKind: m.dueKind, expiresOn: m.expiresOn, followUpDate: m.followUpDate, waitingOn: m.waitingOn,
      isPrivate: m.isPrivate, chatUrl: m.chatUrl, done: mine.length - open.length, total: mine.length,
      quietDays: quiet, stale: quiet >= staleLimit_(m), lastActivity: last,
      next: next ? slim_(next) : null
    };
  });
  const byId = {};
  matters.forEach(function (m) { byId[m.id] = m; });
  const steps = tasks.filter(function (t) { return t.status !== 'Completed' && byId[t.matterId] && t.dueDate; })
    .map(function (t) { const s = slim_(t); s.matter = byId[t.matterId].title; s.isNext = !!(byId[t.matterId].next && byId[t.matterId].next.id === t.id); return s; })
    .sort(function (a, b) { return a.dueDate.localeCompare(b.dueDate); });
  return { today: today, at: isoNow_(), matters: matters, steps: steps,
    alerts: getRows_('Alerts').filter(function (a) { return a.status !== 'dismissed'; }).sort(function (a, b) { return b.createdAt.localeCompare(a.createdAt); }).slice(0, 30) };
}
function slim_(t) {
  const o = {};
  ['id','matterId','title','details','status','priority','dueDate','dueKind','stepNo','instructions','linkUrl','linkLabel','phone','waitingOn','expiresOn','snoozeUntil']
    .forEach(function (k) { o[k] = t[k]; });
  return o;
}
function staleLimit_(m) { return Number(m.staleDays) || MM2.STALE[m.priority] || MM2.STALE.Normal; }

function snoozeTask(taskId, untilDate) {
  const t = getById_('Tasks', taskId);
  if (!t) throw new Error('Step not found.');
  const until = cleanDate_(untilDate), patch = { snoozeUntil: until, updatedAt: isoNow_() };
  // A target date moves with the snooze. A real deadline never moves.
  if (t.dueKind !== 'Deadline' && (!t.dueDate || t.dueDate < until)) { patch.dueDate = until; patch.dueKind = t.dueKind || 'Target'; patch.lastReminderKey = ''; }
  updateRow_('Tasks', taskId, patch);
  logActivity_(t.matterId, 'SNOOZE', 'Task', taskId, 'Reminders paused until ' + until);
  return getById_('Tasks', taskId);
}
function addMatterNote(matterId, text, type) {
  if (!getById_('Matters', matterId)) throw new Error('Matter not found.');
  const rec = { id: makeId_('EVT'), matterId: matterId, date: today_(), type: clean_(type) || 'Update', title: clean_(text).slice(0, 140),
    details: clean_(text).length > 140 ? clean_(text) : '', sourceId: '', createdAt: isoNow_() };
  if (!rec.title) throw new Error('Write the update first.');
  appendRow_('Timeline', rec);
  logActivity_(matterId, 'NOTE', 'Matter', matterId, rec.title);
  return rec;
}
function setFollowUp(matterId, date, waitingOn) {
  updateRow_('Matters', matterId, { followUpDate: cleanDate_(date), waitingOn: clean_(waitingOn), status: clean_(waitingOn) ? 'Waiting' : 'Active', updatedAt: isoNow_() });
  logActivity_(matterId, 'FOLLOW_UP', 'Matter', matterId, clean_(waitingOn) || 'No longer waiting');
  return { ok: true };
}
function dismissAlert(id) {
  if (id === 'all') getRows_('Alerts').forEach(function (a) { if (a.status !== 'dismissed') updateRow_('Alerts', a.id, { status: 'dismissed' }); });
  else updateRow_('Alerts', id, { status: 'dismissed' });
  return { ok: true };
}

// Mind Clear used browser-only storage, so its list never saved. It now lives in Settings, in pieces.
function getMindClear() {
  return getRows_('Settings').filter(function (r) { return /^mindclear-\d+$/.test(r.key); })
    .sort(function (a, b) { return Number(a.key.split('-')[1]) - Number(b.key.split('-')[1]); }).map(function (r) { return r.value.slice(1); }).join('');
}
function saveMindClear(json) {
  const s = String(json || ''), size = 40000, n = Math.ceil(s.length / size);
  if (s.length > 400000) throw new Error('Mind Clear is too large to save.');
  for (var i = 0; i < Math.max(n, 10); i++) {
    const part = s.slice(i * size, (i + 1) * size);
    if (part || getSetting_('mindclear-' + i)) setSetting_('mindclear-' + i, part ? '~' + part : '');
  }
  return { ok: true };
}

// ---------- ALERT ENGINE (hourly) ----------
function getNotifyPrefs() {
  const d = { on: true, due: true, expires: true, followup: true, stale: true, hide: true, from: MM2.QUIET_FROM, to: MM2.QUIET_TO };
  try { return Object.assign(d, JSON.parse(getSetting_('notifyPrefs') || '{}')); } catch (e) { return d; }
}
function saveNotifyPrefs(p) {
  const cur = getNotifyPrefs();
  ['on','due','expires','followup','stale','hide'].forEach(function (k) { if (p && typeof p[k] === 'boolean') cur[k] = p[k]; });
  ['from','to'].forEach(function (k) { const n = Number(p && p[k]); if (p && n >= 0 && n <= 23) cur[k] = n; });
  setSetting_('notifyPrefs', JSON.stringify(cur));
  return cur;
}
function inQuiet_(p, hour) {
  if (p.from === p.to) return false;
  return p.from < p.to ? (hour >= p.from && hour < p.to) : (hour >= p.from || hour < p.to);
}

function runAlertEngine() {
  return withLock_(function () {
    applyInbox_();
    ensureDates_();
    const p = getNotifyPrefs();
    if (!p.on || inQuiet_(p, Number(Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'H')))) return { quiet: true };
    const fresh = makeAlerts_(p);
    if (fresh.length) pushAll_();
    return { alerts: fresh.length };
  });
}

function dueWord_(n) { return n === 0 ? 'due today' : n === 1 ? 'due tomorrow' : n > 0 ? 'due in ' + n + ' days' : Math.abs(n) + (n === -1 ? ' day late' : ' days late'); }
/** Late items come back on day 1, day 3, then every 7 days, until done, snoozed or re-dated. */
function lateStage_(late) { return late < 3 ? 1 : late < 7 ? 3 : Math.floor(late / 7) * 7; }

function makeAlerts_(p) {
  const data = getToday(), have = {}, out = [];
  getRows_('Alerts').forEach(function (a) { have[a.key] = 1; });
  function add(key, kind, m, t, title, body) {
    if (have[key]) return;
    have[key] = 1;
    const a = { id: makeId_('ALR'), key: key, matterId: m.id, taskId: t ? t.id : '', kind: kind, title: title, body: body, isPrivate: m.isPrivate, createdAt: isoNow_(), status: 'new' };
    appendRow_('Alerts', a);
    out.push(a);
  }
  const mm = {};
  data.matters.forEach(function (m) { mm[m.id] = m; });

  data.steps.forEach(function (t) {
    const m = mm[t.matterId];
    if (t.snoozeUntil && t.snoozeUntil > data.today) return;
    if (p.due) {
      const n = dayDiff_(t.dueDate), stage = n < 0 ? 'late' + lateStage_(-n) : MM2.DUE_STAGES.filter(function (s) { return n <= s; }).pop();
      if (stage !== undefined) add(['due', t.id, t.dueDate, stage].join('|'), n < 0 ? 'late' : 'due', m, t, t.title, m.title + ' — ' + dueWord_(n) + (t.dueKind === 'Target' ? ' (target date)' : ''));
    }
    if (p.expires && t.expiresOn) expire(t.expiresOn, m, t, t.title);
  });
  data.matters.forEach(function (m) {
    if (p.expires && m.expiresOn) expire(m.expiresOn, m, null, m.title);
    if (p.due && m.dueDate && m.dueKind === 'Deadline') {
      const n = dayDiff_(m.dueDate), s = n < 0 ? 'late' + lateStage_(-n) : MM2.DUE_STAGES.filter(function (x) { return n <= x; }).pop();
      if (s !== undefined) add(['mdue', m.id, m.dueDate, s].join('|'), n < 0 ? 'late' : 'due', m, null, m.title, 'Deadline ' + dueWord_(n));
    }
    if (p.followup && m.followUpDate && m.followUpDate <= data.today) {
      add(['follow', m.id, m.followUpDate, Math.floor(-dayDiff_(m.followUpDate) / 3)].join('|'), 'followup', m, null, 'Follow up: ' + m.title, m.waitingOn ? 'Still waiting on ' + m.waitingOn + '?' : 'Time to check on this.');
    }
    if (p.stale && m.stale) {
      add(['stale', m.id, m.lastActivity, Math.floor(m.quietDays / staleLimit_(m))].join('|'), 'stale', m, null, 'Still open: ' + m.title,
        'Nothing has happened for ' + m.quietDays + ' days.' + (m.next ? ' Next: ' + m.next.title : ''));
    }
  });
  function expire(date, m, t, title) {
    const n = dayDiff_(date), s = n < 0 ? 'past' : MM2.EXPIRE_STAGES.filter(function (x) { return n <= x; }).pop();
    if (s !== undefined) add(['exp', t ? t.id : m.id, date, s].join('|'), 'expires', m, t, title, m.title + ' — ' + (n < 0 ? 'expired ' + date : n === 0 ? 'expires today' : 'expires in ' + n + (n === 1 ? ' day' : ' days')));
  }
  return out;
}

/** Called by the phone/computer when a push arrives. Returns only what that device hasn't shown. */
function pullAlerts_(token) {
  return withLock_(function () {
    const d = deviceFor_(token, 'pushHash');
    if (!d) return { ok: false, signin: true };
    const hide = getNotifyPrefs().hide, rows = getRows_('Alerts').filter(function (a) { return a.createdAt > d.pulledAt && a.status === 'new'; });
    const now = isoNow_();
    updateRow_('Devices', d.id, { pulledAt: now });
    const words = { late: 'A private step is late.', due: 'A private step is coming due.', expires: 'Something private is about to expire.', followup: 'Time to follow up on a private matter.', stale: 'A private matter has gone quiet.', test: 'Alerts are working.' };
    const list = rows.map(function (a) {
      const secret = hide && a.isPrivate;
      return { id: a.id, kind: a.kind, matterId: a.matterId, title: secret ? 'MatterMind' : a.title, body: secret ? (words[a.kind] || 'A private matter needs you.') + ' Tap to open.' : a.body };
    });
    return { ok: true, alerts: list };
  });
}

function savePush(sub, devId) {
  const ep = clean_(sub && sub.endpoint);
  if (ep && !/^https:\/\/([a-z0-9-]+\.)*(googleapis\.com|mozilla\.com|windows\.com|apple\.com)\//i.test(ep)) throw new Error('That alert address is not recognized.');
  updateRow_('Devices', devId, { endpoint: ep, pulledAt: isoNow_() });
  return { ok: true };
}
function sendTestPush(devId) {
  const d = getById_('Devices', devId);
  if (!d.endpoint) throw new Error('Turn alerts on for this device first.');
  updateRow_('Devices', devId, { pulledAt: plusSeconds_(-5) });
  appendRow_('Alerts', { id: makeId_('ALR'), key: 'test|' + Date.now(), matterId: '', taskId: '', kind: 'test', title: 'MatterMind alerts are on', body: 'This is how reminders will pop up.', isPrivate: '', createdAt: isoNow_(), status: 'new' });
  SpreadsheetApp.flush();
  const code = pushOne_(d);
  if (code < 200 || code > 299) throw new Error('The alert service answered ' + code + '.');
  return { ok: true, code: code };
}
function plusSeconds_(n) { return Utilities.formatDate(new Date(Date.now() + n * 1000), Session.getScriptTimeZone(), "yyyy-MM-dd'T'HH:mm:ss"); }

function pushAll_() {
  SpreadsheetApp.flush();
  const now = isoNow_();
  getRows_('Devices').filter(function (d) { return d.endpoint && !d.revoked && d.expiresAt > now; }).forEach(function (d) {
    try { pushOne_(d); } catch (e) { logActivity_('', 'PUSH_ERROR', 'Device', d.id, String(e.message || e).slice(0, 200)); }
  });
}
/** Sends an empty "wake up" push. No personal text ever passes through Google, Apple or Mozilla. */
function pushOne_(d) {
  const v = vapid_(), aud = d.endpoint.match(/^https:\/\/[^\/]+/)[0];
  const res = UrlFetchApp.fetch(d.endpoint, { method: 'post', payload: '', muteHttpExceptions: true,
    headers: { TTL: '86400', Urgency: 'high', Authorization: 'vapid t=' + vapidJwt_(aud, v.d) + ', k=' + v.pub } });
  const code = res.getResponseCode();
  if (code === 404 || code === 410) updateRow_('Devices', d.id, { endpoint: '' });
  if (code > 299) logActivity_('', 'PUSH_ERROR', 'Device', d.id, code + ' ' + res.getContentText().slice(0, 150));
  return code;
}
function getPushKey() { return vapid_().pub; }

// ---------- WEB PUSH SIGNING (P-256, plain JavaScript: Apps Script has no ES256) ----------
var EC_ = {
  p: BigInt('0xffffffff00000001000000000000000000000000ffffffffffffffffffffffff'),
  n: BigInt('0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551'),
  g: [BigInt('0x6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296'), BigInt('0x4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5')]
};
function mod_(a, m) { const r = a % m; return r < BigInt(0) ? r + m : r; }
function inv_(a, m) {
  var lo = mod_(a, m), hi = m, x = BigInt(1), y = BigInt(0);
  while (lo > BigInt(1)) { const q = hi / lo, t = hi - q * lo, u = y - q * x; hi = lo; lo = t; y = x; x = u; }
  return mod_(x, m);
}
function dbl_(P) { // Jacobian, a = -3
  const p = EC_.p, X = P[0], Y = P[1], Z = P[2], Y2 = mod_(Y * Y, p), Z2 = mod_(Z * Z, p);
  const S = mod_(BigInt(4) * X * Y2, p), M = mod_(BigInt(3) * (X - Z2) * (X + Z2), p), X3 = mod_(M * M - BigInt(2) * S, p);
  return [X3, mod_(M * (S - X3) - BigInt(8) * Y2 * Y2, p), mod_(BigInt(2) * Y * Z, p)];
}
function add_(P, Q) { // Q is affine
  const p = EC_.p, Z2 = mod_(P[2] * P[2], p), H = mod_(Q[0] * Z2 - P[0], p), R = mod_(Q[1] * Z2 * P[2] - P[1], p);
  if (H === BigInt(0)) { if (R === BigInt(0)) return dbl_(P); throw new Error('EC add'); }
  const H2 = mod_(H * H, p), H3 = mod_(H2 * H, p), V = mod_(P[0] * H2, p), X3 = mod_(R * R - H3 - BigInt(2) * V, p);
  return [X3, mod_(R * (V - X3) - P[1] * H3, p), mod_(P[2] * H, p)];
}
function mulG_(k) {
  const bits = k.toString(2);
  var R = [EC_.g[0], EC_.g[1], BigInt(1)];
  for (var i = 1; i < bits.length; i++) { R = dbl_(R); if (bits[i] === '1') R = add_(R, EC_.g); }
  const zi = inv_(R[2], EC_.p), z2 = mod_(zi * zi, EC_.p);
  return [mod_(R[0] * z2, EC_.p), mod_(R[1] * z2 * zi, EC_.p)];
}
function hex64_(b) { return b.toString(16).padStart(64, '0'); }
function b64uHex_(hex) {
  const bytes = hex.match(/../g).map(function (h) { const n = parseInt(h, 16); return n > 127 ? n - 256 : n; });
  return Utilities.base64EncodeWebSafe(bytes).replace(/=+$/, '');
}
function b64uStr_(s) { return Utilities.base64EncodeWebSafe(s, Utilities.Charset.UTF_8).replace(/=+$/, ''); }
function scalar_() { return mod_(BigInt('0x' + hash_(secret_()) + hash_(secret_()).slice(0, 16)), EC_.n - BigInt(1)) + BigInt(1); }

function vapid_() {
  const p = PropertiesService.getScriptProperties();
  var d = p.getProperty('VAPID_D'), pub = p.getProperty('VAPID_PUB');
  if (!d || !pub) {
    const k = scalar_(), P = mulG_(k);
    d = hex64_(k);
    pub = b64uHex_('04' + hex64_(P[0]) + hex64_(P[1]));
    p.setProperties({ VAPID_D: d, VAPID_PUB: pub });
  }
  return { d: d, pub: pub };
}
function vapidJwt_(aud, dHex) {
  const body = b64uStr_('{"typ":"JWT","alg":"ES256"}') + '.' + b64uStr_(JSON.stringify({ aud: aud, exp: Math.floor(Date.now() / 1000) + 43200, sub: MM2.APP_URL }));
  const z = BigInt('0x' + hash_(body)), d = BigInt('0x' + dHex), n = EC_.n;
  for (;;) {
    const k = scalar_(), r = mod_(mulG_(k)[0], n), s = mod_(inv_(k, n) * (z + r * d), n);
    if (r !== BigInt(0) && s !== BigInt(0)) return body + '.' + b64uHex_(hex64_(r) + hex64_(s));
  }
}

// ---------- CHAT INBOX ----------
// A chat drops a JSON file in the private "MatterMind Inbox" folder; the hourly run (or Refresh) applies it once.
function inboxFolder_() {
  const p = PropertiesService.getScriptProperties(), id = p.getProperty('INBOX_FOLDER_ID');
  if (id) { try { return DriveApp.getFolderById(id); } catch (e) {} }
  const it = DriveApp.getRootFolder().getFoldersByName(MM2.INBOX_FOLDER);
  const f = it.hasNext() ? it.next() : DriveApp.createFolder(MM2.INBOX_FOLDER);
  p.setProperty('INBOX_FOLDER_ID', f.getId());
  return f;
}
function syncNow() { const n = applyInbox_(); ensureDates_(); return { applied: n, today: getToday() }; }

function applyInbox_() {
  const seen = {}, files = [], it = inboxFolder_().getFiles();
  getRows_('Inbox').forEach(function (r) { seen[r.id] = 1; });
  while (it.hasNext()) { const f = it.next(); if (!seen[f.getId()]) files.push(f); }
  files.sort(function (a, b) { return a.getDateCreated() - b.getDateCreated(); });
  files.slice(0, 40).forEach(function (f) {
    var result;
    try { result = applyUpdate_(JSON.parse(f.getBlob().getDataAsString('UTF-8'))); }
    catch (e) { result = 'ERROR ' + String(e.message || e).slice(0, 300); }
    appendRow_('Inbox', { id: f.getId(), name: f.getName(), appliedAt: isoNow_(), result: result });
  });
  return files.length;
}

/** Adds or updates only what the file names. It never deletes, and never reopens a step she finished unless told to. */
function applyUpdate_(u) {
  var made = 0, changed = 0;
  (u.matters || []).slice(0, 50).forEach(function (m) {
    const key = clean_(m.key).toLowerCase();
    if (!key) throw new Error('A matter is missing its key.');
    const all = getRows_('Matters');
    var cur = all.find(function (x) { return x.key === key; }) || (m.matchTitle && all.find(function (x) { return normalize_(x.title) === normalize_(m.matchTitle); }));
    if (!cur) {
      const rec = saveMatter(Object.assign({}, m, { id: '', key: key }));
      cur = getById_('Matters', rec.id); made++;
    } else {
      const patch = { key: key, updatedAt: isoNow_() };
      ['title','category','status','goal','desiredResult','agency','referenceNo','priority','notes'].forEach(function (k) { if (typeof m[k] !== 'undefined') patch[k] = clean_(m[k]); });
      if (typeof m.dueDate !== 'undefined') patch.dueDate = cleanDate_(m.dueDate);
      Object.assign(patch, extrasFrom_('Matters', m), { key: key });
      updateRow_('Matters', cur.id, patch);
      logActivity_(cur.id, 'CHAT_UPDATE', 'Matter', cur.id, clean_(u.source).slice(0, 120));
      changed++;
    }
    (m.steps || []).slice(0, 40).forEach(function (s) {
      const sk = clean_(s.key).toLowerCase(), tasks = getRows_('Tasks').filter(function (t) { return t.matterId === cur.id; });
      const t = tasks.find(function (x) { return (sk && x.key === sk) || (s.title && normalize_(x.title) === normalize_(s.title)); });
      if (!t) {
        const t2 = saveTask(Object.assign({}, s, { id: '', matterId: cur.id, key: sk, status: clean_(s.status) || 'Open' }));
        if (/completed/i.test(t2.status)) updateRow_('Tasks', t2.id, { completedAt: isoNow_() });
        return;
      }
      const patch = { updatedAt: isoNow_() };
      ['title','details','priority'].forEach(function (k) { if (typeof s[k] !== 'undefined') patch[k] = clean_(s[k]); });
      if (typeof s.dueDate !== 'undefined') { patch.dueDate = cleanDate_(s.dueDate); if (patch.dueDate !== t.dueDate) patch.lastReminderKey = ''; }
      Object.assign(patch, extrasFrom_('Tasks', s));
      updateRow_('Tasks', t.id, patch);
      if (s.status && s.status !== t.status && (t.status !== 'Completed' || s.reopen === true)) setTaskStatus(t.id, clean_(s.status));
    });
    (m.log || []).slice(0, 40).forEach(function (e) { appendTimelineUnique_(cur.id, e.date || today_(), e.type || 'Update', e.title, e.details || '', 'CHAT'); });
    (m.docs || []).slice(0, 20).forEach(function (d) {
      if (!/^https:\/\//.test(d.url || '') || getRows_('Documents').some(function (x) { return x.matterId === cur.id && x.sourceUrl === d.url; })) return;
      createDocumentRecord_({ matterId: cur.id, sectionId: '', name: d.name || 'Link', mimeType: '', sourceType: 'Chat Link', sourceUrl: d.url, driveFileId: '', driveUrl: d.url, status: 'Linked' });
    });
  });
  return 'ok: ' + made + ' new, ' + changed + ' updated';
}
