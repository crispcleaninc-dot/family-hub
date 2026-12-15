/**
 * MATTERMIND AI — Code.gs  v2.0.2
 * Personal AI Case & Bureaucracy Manager
 *
 * SETUP
 * 1) Create a new standalone Google Apps Script project.
 * 2) Add this file as Code.gs and add Index.html.
 * 3) Run setupApp() once from the Apps Script editor and approve permissions.
 * 4) Deploy > New deployment > Web app.
 *    Recommended: Execute as "Me"; Who has access: "Only myself".
 * 5) Open Settings in the web app, paste your Anthropic API key, and click Save.
 *
 * YOUR API KEY
 * Paste your sk-ant-... key ONLY inside the Settings panel of the running web app.
 * The key is stored in Apps Script Script Properties on the server.
 * It is NEVER placed directly in this file or in Index.html.
 *
 * BUG FIXES IN THIS VERSION (1.2.0)
 * - Fixed 404 error: retired model 'claude-sonnet-4-20250514' replaced with 'claude-sonnet-4-5'
 * - Added getClaudeModelOptions()  — UI Settings panel calls this; was missing from backend
 * - Added repairClaudeConnection() — UI Repair button calls this; was missing from backend
 * - Added getBackendDiagnostics()  — UI Diagnostics button calls this; was missing from backend
 * - Added archiveMatter()          — UI Archive button calls this; was missing from backend
 * - Added restoreMatter()          — UI Restore button calls this; was missing from backend
 * - Version bumped to 1.2.0 to match UI_VERSION and clear the red version-mismatch banner
 *
 * NEW IN v1.3.0
 * - getMatterBundle: adds requirementStats (completeness score) and issueStatus/issueLogic
 * - SCHEMA Sections: added issueStatus and issueLogic columns (auto-added to existing sheets)
 * - analyzeDocument: expanded extraction — appointments, providers, diagnoses, prescriptions,
 *   lab orders, referrals, insurance info, vital signs; auto-populates calendar + providers
 * - analyzeMatter: expanded AI schema with trackStatus, rightNow, nextSteps, missingItems,
 *   blockers, bestPractices, followUpPlan, notNeededYet; warns when 100% tasks + no docs
 * - saveTask: auto-logs timeline event when task is created
 * - setTaskStatus: auto-logs timeline event when task is completed
 * - createDocumentRecord_: auto-logs timeline event when document is added
 * - resolveIssue(): marks issue resolved + logs timeline + caches note
 * - dismissIssue(): marks issue non-issue with required reason + logs timeline
 * - reactivateIssue(): returns resolved/dismissed issue to active
 * - getIssueDetail(): AI plain-language explanation of why an issue matters (cached)
 * - markRequirementComplete(): marks requirement done + logs timeline
 * - getRequirementStats(): returns completeness score for requirements tab header
 * - exportRequirementsChecklist(): formatted .txt checklist for download
 *
 * NEW IN v2.0.0 (Dec 2026) — additions only; see Upgrade.gs
 * - Private sign-in (doGet no longer serves the app to anyone who has the link)
 * - Dates read back as yyyy-MM-dd, so overdue counts and reminders work
 * - New columns are added at the END of Matters and Tasks; older columns are untouched
 */

// ---------- APP CONFIG ----------
const APP = Object.freeze({
  NAME:               'MatterMind AI',
  VERSION:            '2.0.2',
  DB_NAME:            'MatterMind AI Database',
  ROOT_FOLDER_NAME:   'MatterMind AI Files',
  DEFAULT_MODEL:      'claude-sonnet-4-5',   // ← FIXED: retired model replaced
  ANTHROPIC_URL:      'https://api.anthropic.com/v1/messages',
  ANTHROPIC_VERSION:  '2023-06-01',
  MAX_UPLOAD_MB:      8,
  MAX_TEXT_CHARS:     120000,
  MAX_AI_JSON_CHARS:  45000,
  REMINDER_HOURS:     6,
  REMINDER_STAGES:    [7, 3, 1, 0],
});

// Current models available from Anthropic (as of build date).
// Used by getClaudeModelOptions() and repairClaudeConnection().
const KNOWN_CURRENT_MODELS_ = [
  { id: 'claude-sonnet-5-5',          name: 'Claude Sonnet 5.5' },
  { id: 'claude-opus-5-5',            name: 'Claude Opus 5.5' },
  { id: 'claude-haiku-5-5',           name: 'Claude Haiku 5.5' },
  { id: 'claude-sonnet-4-5',          name: 'Claude Sonnet 4.5 (Recommended)' },
  { id: 'claude-opus-4-5',            name: 'Claude Opus 4.5' },
  { id: 'claude-haiku-4-5',           name: 'Claude Haiku 4.5' },
  { id: 'claude-sonnet-4-0',          name: 'Claude Sonnet 4' },
  { id: 'claude-opus-4-0',            name: 'Claude Opus 4' },
  { id: 'claude-3-5-sonnet-20241022', name: 'Claude 3.5 Sonnet' },
  { id: 'claude-3-5-haiku-20241022',  name: 'Claude 3.5 Haiku' },
  { id: 'claude-3-opus-20240229',     name: 'Claude 3 Opus' },
];

const SCHEMA = Object.freeze({
  Matters: [
    'id','title','category','status','goal','desiredResult','agency','referenceNo',
    'priority','dueDate','folderId','notes','createdAt','updatedAt',
    // v2.0.0
    'key','dueKind','expiresOn','followUpDate','waitingOn','isPrivate','chatUrl','staleDays'
  ],
  Sections: [
    'id','matterId','parentId','title','description','sortOrder',
    'issueStatus','issueLogic','createdAt','updatedAt'
  ],
  Documents: [
    'id','matterId','sectionId','name','mimeType','sourceType','sourceUrl','driveFileId',
    'driveUrl','status','analysisStatus','summary','analysisJson','createdAt','updatedAt'
  ],
  Tasks: [
    'id','matterId','sectionId','title','details','status','priority','dueDate',
    'reminderEmail','reminderDate','lastReminderKey','lastReminderAt','createdAt','updatedAt',
    // v2.0.0
    'key','stepNo','dueKind','instructions','linkUrl','linkLabel','phone','waitingOn','expiresOn','snoozeUntil','completedAt'
  ],
  Requirements: [
    'id','matterId','sectionId','name','status','priority','reason','sourceId','createdAt','updatedAt'
  ],
  Timeline: [
    'id','matterId','date','type','title','details','sourceId','createdAt'
  ],
  EmailWatches: [
    'id','matterId','label','sender','keywords','lastScanAt','createdAt','updatedAt'
  ],
  AIAnalysis: [
    'id','matterId','type','prompt','responseJson','createdAt'
  ],
  Settings: ['key','value','updatedAt'],
  ActivityLog: ['id','matterId','action','entityType','entityId','details','createdAt'],
  // v2.0.0
  Devices: ['id','label','tokenHash','pushHash','endpoint','createdAt','lastSeenAt','expiresAt','pulledAt','revoked'],
  Alerts:  ['id','key','matterId','taskId','kind','title','body','isPrivate','createdAt','status'],
  Inbox:   ['id','name','appliedAt','result']
});

// ---------- WEB APP ----------
// v2.0.0: the app itself now opens from MM2.APP_URL and needs a private sign-in. This address
// answers with plain text only, because any page served here would let whoever has the link
// run the server functions. Index (the v1.4 page) stays in the project as a backup.
function doGet() {
  return ContentService.createTextOutput('MatterMind has moved. Open it here: ' + MM2.APP_URL);
}

// ---------- INITIAL SETUP ----------
function setupApp() {
  const ss = ensureDatabase_();
  const folder = ensureRootFolder_();
  ensureReminderTrigger_();
  setSetting_('timezone', Session.getScriptTimeZone() || 'America/Detroit');
  logActivity_('', 'SETUP', 'App', APP.VERSION, 'Initial setup completed');
  return {
    ok: true,
    spreadsheetUrl: ss.getUrl(),
    rootFolderUrl: folder.getUrl(),
    reminderTriggerInstalled: hasReminderTrigger_()
  };
}

function ensureApp_() {
  getDb_();
  ensureRootFolder_();
}

// ---------- BOOTSTRAP / READ ----------
function getBootstrap() {
  ensureApp_();
  const matters = getRows_('Matters')
    .sort((a,b) => String(b.updatedAt || '').localeCompare(String(a.updatedAt || '')));
  const tasks = getRows_('Tasks');
  const docs = getRows_('Documents');
  const now = new Date();

  const stats = {
    activeMatters: matters.filter(m => !['Completed','Archived'].includes(m.status)).length,
    openTasks:     tasks.filter(t => t.status !== 'Completed').length,
    overdueTasks:  tasks.filter(t => t.status !== 'Completed' && t.dueDate && new Date(t.dueDate + 'T23:59:59') < now).length,
    documents:     docs.length
  };

  return {
    app: { name: APP.NAME, version: APP.VERSION, maxUploadMb: APP.MAX_UPLOAD_MB },
    matters,
    stats,
    settings: getSafeSettings_()
  };
}

function getMatterBundle(matterId) {
  ensureApp_();
  var matter = getById_('Matters', matterId);
  if (!matter) throw new Error('Matter not found.');

  var allSections = getRows_('Sections').filter(function(x) { return x.matterId === matterId; });
  var allDocs     = getRows_('Documents').filter(function(x) { return x.matterId === matterId; });
  var allTasks    = getRows_('Tasks').filter(function(x) { return x.matterId === matterId; });
  var allReqs     = getRows_('Requirements').filter(function(x) { return x.matterId === matterId; });
  var allTimeline = getRows_('Timeline').filter(function(x) { return x.matterId === matterId; });
  var allAI       = getRows_('AIAnalysis').filter(function(x) { return x.matterId === matterId; });
  var allWatches  = getRows_('EmailWatches').filter(function(x) { return x.matterId === matterId; });

  // Completion stats for requirements
  var totalReqs    = allReqs.length;
  var completeReqs = allReqs.filter(function(r) { return /complete/i.test(r.status || ''); }).length;
  var reqScore     = totalReqs > 0 ? Math.round((completeReqs / totalReqs) * 100) : 0;

  return {
    matter:       matter,
    sections:     allSections,
    documents:    allDocs.sort(function(a,b){ return String(b.createdAt).localeCompare(String(a.createdAt)); }),
    tasks:        allTasks.sort(taskSort_),
    requirements: allReqs,
    emailWatches: allWatches,
    requirementStats: { total: totalReqs, complete: completeReqs, score: reqScore },
    timeline:     allTimeline.sort(function(a,b){ return String(b.date||'').localeCompare(String(a.date||'')); }),
    ai:           allAI.sort(function(a,b){ return String(b.createdAt).localeCompare(String(a.createdAt)); }).slice(0,10)
  };
}

function taskSort_(a,b) {
  const statusA = a.status === 'Completed' ? 1 : 0;
  const statusB = b.status === 'Completed' ? 1 : 0;
  if (statusA !== statusB) return statusA - statusB;
  const da = a.dueDate || '9999-12-31';
  const db = b.dueDate || '9999-12-31';
  return da.localeCompare(db);
}

// ---------- SETTINGS ----------
function getSafeSettings_() {
  const p = PropertiesService.getScriptProperties();
  const configuredModel = p.getProperty('ANTHROPIC_MODEL') || APP.DEFAULT_MODEL;
  const lastResolvedModel = p.getProperty('LAST_RESOLVED_MODEL') || '';
  return {
    apiKeySet:            !!p.getProperty('ANTHROPIC_API_KEY'),
    model:                configuredModel,
    lastResolvedModel:    lastResolvedModel,
    reminderEmail:        getSetting_('reminderEmail') || '',
    senderName:           getSetting_('senderName') || APP.NAME,
    timezone:             getSetting_('timezone') || Session.getScriptTimeZone() || 'America/Detroit',
    reminderTriggerInstalled: hasReminderTrigger_(),
    databaseUrl:          getDb_().getUrl(),
    rootFolderUrl:        getRootFolder_().getUrl()
  };
}

function saveSettings(data) {
  data = data || {};
  const p = PropertiesService.getScriptProperties();

  if (data.apiKey && String(data.apiKey).trim()) {
    p.setProperty('ANTHROPIC_API_KEY', String(data.apiKey).trim());
  }

  const modelChoice = String(data.model || '').trim().toUpperCase();
  if (modelChoice && modelChoice !== 'AUTO') {
    p.setProperty('ANTHROPIC_MODEL', String(data.model).trim());
  } else if (modelChoice === 'AUTO' || !modelChoice) {
    // Auto: clear any saved model so resolveModel_() picks the best available
    p.deleteProperty('ANTHROPIC_MODEL');
  }

  if (typeof data.reminderEmail !== 'undefined') setSetting_('reminderEmail', String(data.reminderEmail || '').trim());
  if (typeof data.senderName    !== 'undefined') setSetting_('senderName',    String(data.senderName    || APP.NAME).trim());
  if (data.installReminderTrigger) ensureReminderTrigger_();

  return getSafeSettings_();
}

function clearAnthropicKey() {
  const p = PropertiesService.getScriptProperties();
  p.deleteProperty('ANTHROPIC_API_KEY');
  p.deleteProperty('LAST_RESOLVED_MODEL');
  return getSafeSettings_();
}

// ---------- MODEL RESOLUTION (NEW) ----------
/**
 * Returns the list of known current models and the currently resolved model.
 * Called by the UI's Settings panel to populate the model dropdown.
 */
function getClaudeModelOptions() {
  const p = PropertiesService.getScriptProperties();
  const configured = String(p.getProperty('ANTHROPIC_MODEL') || '').replace(/^auto$/i, '');
  const lastResolved = p.getProperty('LAST_RESOLVED_MODEL') || APP.DEFAULT_MODEL;

  return {
    models:   KNOWN_CURRENT_MODELS_,
    resolved: configured || lastResolved || APP.DEFAULT_MODEL
  };
}

/**
 * Resolves which model to actually use for a Claude call.
 * Priority: explicitly saved model → default model.
 * Saves the resolved model so diagnostics can report it.
 */
function resolveModel_() {
  const p = PropertiesService.getScriptProperties();
  const saved = String(p.getProperty('ANTHROPIC_MODEL') || '').trim();

  // If the saved value is stale (the retired model), clear it and use default
  const RETIRED_MODELS = [
    'claude-sonnet-4-20250514',
    'claude-opus-4-20250514',
    'claude-haiku-4-20250514',
    'claude-3-5-sonnet-20240620',
    'claude-3-haiku-20240307',
  ];

  if (!saved || saved.toUpperCase() === 'AUTO' || RETIRED_MODELS.includes(saved)) {
    if (saved) p.deleteProperty('ANTHROPIC_MODEL'); // clear the bad value
    p.setProperty('LAST_RESOLVED_MODEL', APP.DEFAULT_MODEL);
    return APP.DEFAULT_MODEL;
  }

  p.setProperty('LAST_RESOLVED_MODEL', saved);
  return saved;
}

/**
 * Clears any stale model, resets to a known-good model, runs a test call, and reports.
 * Called by the UI's "Repair Claude Connection" button.
 */
function repairClaudeConnection() {
  const p = PropertiesService.getScriptProperties();

  // 1. Clear any saved (potentially stale) model
  p.deleteProperty('ANTHROPIC_MODEL');
  p.deleteProperty('LAST_RESOLVED_MODEL');

  // 2. Resolve fresh
  const model = resolveModel_();

  // 3. Run a test call with the fresh model
  const key = p.getProperty('ANTHROPIC_API_KEY');
  if (!key) throw new Error('API key not configured. Save your Anthropic API key in Settings first, then repair.');

  const testPayload = {
    model,
    max_tokens: 40,
    system: 'You are a connection test.',
    messages: [{ role: 'user', content: [{ type: 'text', text: 'Reply with exactly: MatterMind AI connected' }] }]
  };

  const response = UrlFetchApp.fetch(APP.ANTHROPIC_URL, {
    method: 'post',
    contentType: 'application/json',
    headers: { 'x-api-key': key, 'anthropic-version': APP.ANTHROPIC_VERSION },
    payload: JSON.stringify(testPayload),
    muteHttpExceptions: true
  });

  const code = response.getResponseCode();
  const text = response.getContentText();

  if (code < 200 || code >= 300) {
    let msg = text;
    try { const parsed = JSON.parse(text); msg = parsed.error?.message || text; } catch(e) {}
    throw new Error('Repair test failed (' + code + '): ' + msg.slice(0, 800) +
      '\n\nTip: Verify your API key is correct and has credits. The model used was: ' + model);
  }

  // 4. Confirm the response and save the verified model
  const json = JSON.parse(text);
  const output = (json.content || []).filter(x => x.type === 'text').map(x => x.text).join('');
  p.setProperty('LAST_RESOLVED_MODEL', model);

  logActivity_('', 'REPAIR_CLAUDE', 'Settings', model, 'Repair test passed');
  return { ok: true, model, version: APP.VERSION, response: output };
}

/**
 * Returns raw diagnostic data for the "Diagnostics" button in Settings.
 */
function getBackendDiagnostics() {
  const p = PropertiesService.getScriptProperties();
  const configured = p.getProperty('ANTHROPIC_MODEL') || '(auto)';
  const lastResolved = p.getProperty('LAST_RESOLVED_MODEL') || '(none)';

  let modelError = '';
  const RETIRED = ['claude-sonnet-4-20250514','claude-opus-4-20250514','claude-haiku-4-20250514'];
  if (RETIRED.includes(configured)) {
    modelError = 'Saved model "' + configured + '" is retired and will cause 404 errors. Click Repair Claude Connection.';
  }

  return {
    appVersion:      APP.VERSION,
    apiKeySet:       !!p.getProperty('ANTHROPIC_API_KEY'),
    configuredModel: configured,
    resolvedModel:   lastResolved,
    lastResolvedModel: lastResolved,
    modelError,
    defaultModel:    APP.DEFAULT_MODEL,
    timezone:        Session.getScriptTimeZone()
  };
}

// ---------- MATTERS ----------
function saveMatter(data) {
  if (!data || !String(data.title || '').trim()) throw new Error('Matter title is required.');

  const now = isoNow_();
  let record;

  if (data.id) {
    record = updateRow_('Matters', data.id, {
      title:         clean_(data.title),
      category:      clean_(data.category),
      status:        clean_(data.status) || 'Active',
      goal:          clean_(data.goal),
      desiredResult: clean_(data.desiredResult),
      agency:        clean_(data.agency),
      referenceNo:   clean_(data.referenceNo),
      priority:      clean_(data.priority) || 'Normal',
      dueDate:       cleanDate_(data.dueDate),
      notes:         clean_(data.notes),
      updatedAt:     now
    });
    record = saveExtras_('Matters', data.id, data) || record;
    logActivity_(data.id, 'UPDATE', 'Matter', data.id, 'Matter updated');
    return record;
  }

  const id = makeId_('MAT');
  const folder = ensureMatterFolder_(id, data.title);
  record = {
    id,
    title:         clean_(data.title),
    category:      clean_(data.category),
    status:        clean_(data.status) || 'Active',
    goal:          clean_(data.goal),
    desiredResult: clean_(data.desiredResult),
    agency:        clean_(data.agency),
    referenceNo:   clean_(data.referenceNo),
    priority:      clean_(data.priority) || 'Normal',
    dueDate:       cleanDate_(data.dueDate),
    folderId:      folder.getId(),
    notes:         clean_(data.notes),
    createdAt:     now,
    updatedAt:     now
  };
  Object.assign(record, extrasFrom_('Matters', data));
  appendRow_('Matters', record);
  appendRow_('Timeline', {
    id: makeId_('EVT'), matterId: id, date: today_(), type: 'Matter',
    title: 'Matter created', details: record.goal || record.title, sourceId: id, createdAt: now
  });
  logActivity_(id, 'CREATE', 'Matter', id, 'Matter created');
  return record;
}

function deleteMatter(matterId) {
  const matter = getById_('Matters', matterId);
  if (!matter) return { ok: true };

  ['Sections','Documents','Tasks','Requirements','Timeline','AIAnalysis','ActivityLog','EmailWatches','Alerts']
    .forEach(name => deleteRowsWhere_(name, r => r.matterId === matterId));
  deleteRowById_('Matters', matterId);

  if (matter.folderId) {
    try { DriveApp.getFolderById(matter.folderId).setTrashed(true); } catch (e) {}
  }
  return { ok: true };
}

/**
 * Archives a matter: sets status to Archived so it leaves the active list
 * and reminder emails are paused. All data is preserved.
 * Called by the UI's "Archive Matter" button.
 */
function archiveMatter(matterId) {
  const matter = getById_('Matters', matterId);
  if (!matter) throw new Error('Matter not found.');

  updateRow_('Matters', matterId, { status: 'Archived', updatedAt: isoNow_() });
  appendRow_('Timeline', {
    id: makeId_('EVT'), matterId, date: today_(), type: 'Matter',
    title: 'Matter archived', details: 'Archived. Records and documents preserved. Reminders paused.',
    sourceId: matterId, createdAt: isoNow_()
  });
  logActivity_(matterId, 'ARCHIVE', 'Matter', matterId, 'Matter archived');
  return { ok: true };
}

/**
 * Restores an archived matter to Active status and resumes reminder functionality.
 * Called by the UI's "Restore Matter" button.
 */
function restoreMatter(matterId) {
  const matter = getById_('Matters', matterId);
  if (!matter) throw new Error('Matter not found.');

  updateRow_('Matters', matterId, { status: 'Active', updatedAt: isoNow_() });
  appendRow_('Timeline', {
    id: makeId_('EVT'), matterId, date: today_(), type: 'Matter',
    title: 'Matter restored', details: 'Restored to Active. Reminders will resume.',
    sourceId: matterId, createdAt: isoNow_()
  });
  logActivity_(matterId, 'RESTORE', 'Matter', matterId, 'Matter restored to Active');
  return { ok: true };
}

// ---------- SECTIONS ----------
function saveSection(data) {
  if (!data || !data.matterId || !String(data.title || '').trim()) {
    throw new Error('Matter and section title are required.');
  }
  const now = isoNow_();

  if (data.id) {
    const result = updateRow_('Sections', data.id, {
      parentId:    clean_(data.parentId),
      title:       clean_(data.title),
      description: clean_(data.description),
      sortOrder:   Number(data.sortOrder || 0),
      updatedAt:   now
    });
    logActivity_(data.matterId, 'UPDATE', 'Section', data.id, data.title);
    return result;
  }

  const record = {
    id:          makeId_('SEC'),
    matterId:    data.matterId,
    parentId:    clean_(data.parentId),
    title:       clean_(data.title),
    description: clean_(data.description),
    sortOrder:   Number(data.sortOrder || 0),
    createdAt:   now,
    updatedAt:   now
  };
  appendRow_('Sections', record);
  logActivity_(data.matterId, 'CREATE', 'Section', record.id, record.title);
  return record;
}

function deleteSection(sectionId) {
  const section = getById_('Sections', sectionId);
  if (!section) return { ok: true };

  const all = getRows_('Sections');
  const ids = collectChildSectionIds_(all, sectionId);
  ids.push(sectionId);

  ids.forEach(id => deleteRowById_('Sections', id));

  getRows_('Documents').filter(d => ids.includes(d.sectionId))
    .forEach(d => updateRow_('Documents', d.id, { sectionId: '', updatedAt: isoNow_() }));
  getRows_('Tasks').filter(t => ids.includes(t.sectionId))
    .forEach(t => updateRow_('Tasks', t.id, { sectionId: '', updatedAt: isoNow_() }));
  getRows_('Requirements').filter(r => ids.includes(r.sectionId))
    .forEach(r => updateRow_('Requirements', r.id, { sectionId: '', updatedAt: isoNow_() }));

  logActivity_(section.matterId, 'DELETE', 'Section', sectionId, section.title);
  return { ok: true };
}

function collectChildSectionIds_(sections, parentId) {
  let out = [];
  sections.filter(s => s.parentId === parentId).forEach(s => {
    out.push(s.id);
    out = out.concat(collectChildSectionIds_(sections, s.id));
  });
  return out;
}

// ---------- TASKS ----------
function saveTask(data) {
  if (!data || !data.matterId || !String(data.title || '').trim()) throw new Error('Task title is required.');
  if (!data.id && clean_(data.key)) { // a retry from an offline phone must not add the step twice
    var twin = getRows_('Tasks').find(function (t) { return t.matterId === data.matterId && t.key === clean_(data.key); });
    if (twin) data.id = twin.id;
  }
  var now = isoNow_();
  var payload = {
    matterId: data.matterId, sectionId: clean_(data.sectionId),
    title: clean_(data.title), details: clean_(data.details),
    status: clean_(data.status) || 'Open', priority: clean_(data.priority) || 'Normal',
    dueDate: cleanDate_(data.dueDate), reminderEmail: clean_(data.reminderEmail),
    reminderDate: cleanDate_(data.reminderDate), updatedAt: now
  };

  if (data.id) {
    Object.assign(payload, extrasFrom_('Tasks', data));
    var before = getById_('Tasks', data.id);
    if (before && before.dueDate !== payload.dueDate) payload.lastReminderKey = ''; // new date, new reminders
    var result = updateRow_('Tasks', data.id, payload);
    logActivity_(data.matterId, 'UPDATE', 'Task', data.id, data.title);
    return result;
  }

  payload.id              = makeId_('TASK');
  payload.lastReminderKey = '';
  payload.lastReminderAt  = '';
  payload.createdAt       = now;
  Object.assign(payload, extrasFrom_('Tasks', data));
  appendRow_('Tasks', payload);

  // AUTO-TIMELINE: log task created
  appendRow_('Timeline', {
    id: makeId_('EVT'), matterId: data.matterId, date: today_(),
    type: 'Task', title: 'Task created: ' + payload.title,
    details: (payload.details || '') + (payload.dueDate ? ' — Due: ' + payload.dueDate : ''),
    sourceId: payload.id, createdAt: now
  });

  logActivity_(data.matterId, 'CREATE', 'Task', payload.id, payload.title);
  return payload;
}

function setTaskStatus(taskId, status) {
  var task = getById_('Tasks', taskId);
  if (!task) throw new Error('Task not found.');
  var result = updateRow_('Tasks', taskId, {
    status: clean_(status), updatedAt: isoNow_(),
    completedAt: String(status).toLowerCase() === 'completed' ? isoNow_() : ''
  });

  // AUTO-TIMELINE: log task completed
  if (String(status).toLowerCase() === 'completed') {
    appendRow_('Timeline', {
      id: makeId_('EVT'), matterId: task.matterId, date: today_(),
      type: 'Task', title: 'Task completed: ' + task.title,
      details: 'Marked complete.',
      sourceId: taskId, createdAt: isoNow_()
    });
  }

  logActivity_(task.matterId, 'STATUS', 'Task', taskId, status);
  return result;
}

function deleteTask(taskId) {
  const task = getById_('Tasks', taskId);
  if (task) logActivity_(task.matterId, 'DELETE', 'Task', taskId, task.title);
  deleteRowById_('Tasks', taskId);
  return { ok: true };
}

// ---------- DEVICE UPLOADS ----------
function uploadFile(data) {
  if (!data || !data.matterId || !data.name || !data.base64) throw new Error('Invalid upload.');
  const approxMb = (data.base64.length * 3 / 4) / (1024 * 1024);
  if (approxMb > APP.MAX_UPLOAD_MB) {
    throw new Error('This app accepts files up to ' + APP.MAX_UPLOAD_MB + ' MB each. Upload larger files to Drive and add the Drive link instead.');
  }

  const matter = getById_('Matters', data.matterId);
  if (!matter) throw new Error('Matter not found.');

  const folder = getMatterFolder_(matter);
  const bytes  = Utilities.base64Decode(data.base64);
  const blob   = Utilities.newBlob(bytes, data.mimeType || 'application/octet-stream', data.name);
  const file   = folder.createFile(blob);

  const record = createDocumentRecord_({
    matterId:    data.matterId,
    sectionId:   data.sectionId || '',
    name:        data.name,
    mimeType:    data.mimeType || file.getMimeType(),
    sourceType:  'Device Upload',
    sourceUrl:   '',
    driveFileId: file.getId(),
    driveUrl:    file.getUrl(),
    status:      'Stored'
  });

  logActivity_(data.matterId, 'UPLOAD', 'Document', record.id, record.name);
  return record;
}

// ---------- GOOGLE DRIVE / ONEDRIVE / WEB LINKS ----------
function addLinkedDocument(data) {
  if (!data || !data.matterId || !String(data.url || '').trim()) throw new Error('A link is required.');
  const url  = String(data.url).trim();
  const name = clean_(data.name) || deriveNameFromUrl_(url);

  if (isGoogleDriveUrl_(url)) {
    return importGoogleDriveLink_({ matterId: data.matterId, sectionId: data.sectionId || '', url, name });
  }

  if (isOneDriveUrl_(url)) {
    const imported = tryImportPublicUrl_(data.matterId, data.sectionId || '', url, name, 'OneDrive');
    if (imported) return imported;
    return createDocumentRecord_({
      matterId: data.matterId, sectionId: data.sectionId || '', name,
      mimeType: 'text/uri-list', sourceType: 'OneDrive Link', sourceUrl: url,
      driveFileId: '', driveUrl: '', status: 'Linked - private/download required for AI'
    });
  }

  const imported = tryImportPublicUrl_(data.matterId, data.sectionId || '', url, name, 'Web');
  if (imported) return imported;

  return createDocumentRecord_({
    matterId: data.matterId, sectionId: data.sectionId || '', name,
    mimeType: 'text/uri-list', sourceType: 'Web Link', sourceUrl: url,
    driveFileId: '', driveUrl: '', status: 'Linked'
  });
}

function importGoogleDriveLink_(data) {
  const fileId = extractGoogleFileId_(data.url);
  if (!fileId) throw new Error('Could not find a Google Drive file ID in that link.');

  const source = DriveApp.getFileById(fileId);
  const matter = getById_('Matters', data.matterId);
  const folder = getMatterFolder_(matter);
  let created, mime, name;

  mime = source.getMimeType();
  name = data.name || source.getName();

  if (mime.indexOf('application/vnd.google-apps') === 0) {
    const pdf = source.getAs(MimeType.PDF).setName(stripExtension_(name) + '.pdf');
    created = folder.createFile(pdf);
    mime    = 'application/pdf';
    name    = created.getName();
  } else {
    created = source.makeCopy(source.getName(), folder);
    mime    = created.getMimeType();
    name    = data.name || created.getName();
  }

  const record = createDocumentRecord_({
    matterId: data.matterId, sectionId: data.sectionId || '', name, mimeType: mime,
    sourceType: 'Google Drive', sourceUrl: data.url,
    driveFileId: created.getId(), driveUrl: created.getUrl(), status: 'Stored'
  });
  logActivity_(data.matterId, 'IMPORT', 'Document', record.id, record.name);
  return record;
}

function tryImportPublicUrl_(matterId, sectionId, url, name, sourceLabel) {
  try {
    const response = UrlFetchApp.fetch(url, { muteHttpExceptions: true, followRedirects: true });
    if (response.getResponseCode() < 200 || response.getResponseCode() >= 300) return null;

    const headers = response.getAllHeaders();
    const type    = String(headers['Content-Type'] || headers['content-type'] || '').split(';')[0].trim();
    if (!type || type.indexOf('text/html') === 0) return null;

    const blob = response.getBlob();
    if (blob.getBytes().length > APP.MAX_UPLOAD_MB * 1024 * 1024) return null;

    const matter    = getById_('Matters', matterId);
    const folder    = getMatterFolder_(matter);
    const finalName = name || blob.getName() || ('Imported-' + Date.now());
    const file      = folder.createFile(blob.setName(finalName));

    return createDocumentRecord_({
      matterId, sectionId, name: finalName, mimeType: type || file.getMimeType(),
      sourceType: sourceLabel + ' Public Link', sourceUrl: url,
      driveFileId: file.getId(), driveUrl: file.getUrl(), status: 'Stored'
    });
  } catch (e) { return null; }
}

function deleteDocument(documentId) {
  const doc = getById_('Documents', documentId);
  if (!doc) return { ok: true };
  if (doc.driveFileId) {
    try { DriveApp.getFileById(doc.driveFileId).setTrashed(true); } catch (e) {}
  }
  deleteRowById_('Documents', documentId);
  logActivity_(doc.matterId, 'DELETE', 'Document', documentId, doc.name);
  return { ok: true };
}

function moveDocument(documentId, sectionId) {
  const doc = getById_('Documents', documentId);
  if (!doc) throw new Error('Document not found.');
  return updateRow_('Documents', documentId, { sectionId: sectionId || '', updatedAt: isoNow_() });
}

function createDocumentRecord_(d) {
  var now = isoNow_();
  var record = {
    id: makeId_('DOC'), matterId: d.matterId, sectionId: d.sectionId || '',
    name: clean_(d.name), mimeType: clean_(d.mimeType), sourceType: clean_(d.sourceType),
    sourceUrl: clean_(d.sourceUrl), driveFileId: clean_(d.driveFileId), driveUrl: clean_(d.driveUrl),
    status: d.status || 'Stored', analysisStatus: 'Not analyzed',
    summary: '', analysisJson: '', createdAt: now, updatedAt: now
  };
  appendRow_('Documents', record);

  // AUTO-TIMELINE: log document added
  appendRow_('Timeline', {
    id: makeId_('EVT'), matterId: d.matterId, date: today_(),
    type: 'Document', title: 'Document added: ' + record.name,
    details: 'Source: ' + record.sourceType,
    sourceId: record.id, createdAt: now
  });

  return record;
}

// ---------- DOCUMENT AI ----------
function analyzeDocument(documentId) {
  var doc = getById_('Documents', documentId);
  if (!doc) throw new Error('Document not found.');
  if (!doc.driveFileId) {
    throw new Error('This link has no local readable copy yet. Download the file and upload it, or use an accessible Google Drive or public direct-download link.');
  }

  updateRow_('Documents', documentId, { analysisStatus: 'Analyzing', updatedAt: isoNow_() });

  try {
    var matter  = getById_('Matters', doc.matterId);
    var content = buildClaudeContentForFile_(doc.driveFileId, doc.mimeType, doc.name);

    var prompt = [
      'Analyze this document for a personal matter-management application.',
      'Matter: ' + matter.title,
      'Goal: ' + (matter.goal || 'Not stated'),
      'Desired result: ' + (matter.desiredResult || 'Not stated'),
      '',
      'Return ONLY valid JSON. No markdown fences.',
      'IMPORTANT: Extract EVERYTHING that can auto-populate the app features:',
      '- Appointments, specialist referrals, and follow-up dates go on the calendar',
      '- Provider names, NPI, specialties go into the provider directory',
      '- Diagnoses, prescriptions, and lab orders go into requirements/records',
      '- Insurance info, authorization numbers go into requirements',
      '',
      'Use this schema exactly:',
      JSON.stringify({
        summary: 'concise but useful summary',
        documentType: 'notice/letter/form/email/transcript/prescription/referral/lab_order/eob/record/other',
        relevance: 'High/Medium/Low',
        suggestedSection: 'best issue/category name',
        keyFacts: [{ fact:'', classification:'FACT|USER_STATEMENT|AI_INFERENCE|UNVERIFIED|CONFLICT', confidence:'High|Medium|Low' }],
        dates: [{ date:'YYYY-MM-DD or original wording', label:'', importance:'High|Medium|Low' }],
        // APPOINTMENTS — auto-populates calendar
        appointments: [{ date:'YYYY-MM-DD', time:'HH:MM AM/PM or blank', provider:'', specialty:'', location:'', type:'Annual Physical|Dental|Eye Exam|Specialist|Follow-up|Lab Work|Procedure|Therapy|Other', notes:'' }],
        // PROVIDERS — auto-populates provider directory
        providers: [{ name:'', npi:'', specialty:'', phone:'', address:'', role:'ordering|treating|referring|consulting' }],
        // REFERRALS & SPECIALISTS
        referrals: [{ specialistType:'', reason:'', urgency:'Urgent|Routine|STAT', notes:'' }],
        // CLINICAL
        diagnoses: [{ code:'ICD-10 if present', description:'', status:'active|resolved|chronic' }],
        prescriptions: [{ medication:'', dose:'', frequency:'', prescriber:'', refills:'' }],
        labOrders: [{ test:'', orderedBy:'', dueDate:'', status:'ordered|resulted|pending' }],
        vitalSigns: [{ type:'', value:'', date:'' }],
        // INSURANCE
        insuranceInfo: { insurer:'', memberId:'', groupId:'', authNumber:'', authStatus:'', coveredServices:'' },
        // STANDARD
        people: [{ name:'', role:'' }],
        organizations: [{ name:'', role:'' }],
        requirements: [{ name:'', status:'Required|Recommended|Possibly Required', reason:'' }],
        commitments: [{ who:'', commitment:'', dueDate:'' }],
        contradictions: [{ statement:'', conflictsWith:'', explanation:'' }],
        nextActions: [{ title:'', details:'', priority:'High|Normal|Low', dueDate:'' }],
        questions: ['clarifying question']
      })
    ].join('\n');

    content.push({ type:'text', text: prompt });
    var aiText   = callClaude_(content, systemPrompt_(), 5000);
    var analysis = parseJsonFromAi_(aiText);

    updateRow_('Documents', documentId, {
      analysisStatus: 'Analyzed',
      summary:        clean_(analysis.summary).slice(0, 12000),
      analysisJson:   safeJsonCell_(analysis),
      updatedAt:      isoNow_()
    });

    if (analysis.suggestedSection) {
      var section = ensureNamedSection_(doc.matterId, analysis.suggestedSection, '');
      updateRow_('Documents', documentId, { sectionId: section.id, updatedAt: isoNow_() });
    }

    // Auto-populate dates → timeline
    (analysis.dates || []).filter(function(x) { return x.date; }).slice(0,12).forEach(function(x) {
      appendTimelineUnique_(doc.matterId, x.date, 'Document date', x.label || doc.name, 'Detected in ' + doc.name, documentId);
    });

    // Auto-populate appointments → timeline
    (analysis.appointments || []).filter(function(a) { return a.date; }).slice(0,10).forEach(function(a) {
      var label = (a.type || 'Appointment') + (a.provider ? ' — ' + a.provider : '') + (a.time ? ' at ' + a.time : '');
      appendTimelineUnique_(doc.matterId, a.date, 'Appointment', label, a.notes || a.specialty || '', documentId);
    });

    // Auto-populate requirements
    (analysis.requirements || []).slice(0,12).forEach(function(r) {
      upsertRequirement_(doc.matterId, '', r.name, r.status || 'Possibly Required', 'Normal', r.reason || '', documentId);
    });

    // Auto-create provider section entries
    (analysis.providers || []).slice(0,8).forEach(function(p) {
      if (p.name) {
        ensureNamedSection_(doc.matterId, 'Provider: ' + p.name, '', p.specialty ? 'Specialty: ' + p.specialty + (p.npi ? ' | NPI: ' + p.npi : '') : '');
      }
    });

    // Auto-add referrals as requirements
    (analysis.referrals || []).slice(0,6).forEach(function(r) {
      if (r.specialistType) {
        upsertRequirement_(doc.matterId, '', 'Referral: ' + r.specialistType, 'Required', r.urgency === 'Urgent' ? 'High' : 'Normal', r.reason || '', documentId);
      }
    });

    // Auto-add diagnoses to requirements if unresolved
    (analysis.diagnoses || []).slice(0,6).forEach(function(d) {
      if (d.status !== 'resolved' && d.description) {
        upsertRequirement_(doc.matterId, '', 'Diagnosis documentation: ' + d.description, 'Recommended', 'Normal', d.code ? 'ICD-10: ' + d.code : '', documentId);
      }
    });

    // Auto-add lab orders
    (analysis.labOrders || []).filter(function(l) { return l.status === 'ordered' || l.status === 'pending'; }).slice(0,5).forEach(function(l) {
      upsertRequirement_(doc.matterId, '', 'Lab result needed: ' + l.test, 'Required', 'High', 'Ordered by ' + (l.orderedBy || 'provider'), documentId);
    });

    // Timeline event for document analyzed
    appendRow_('Timeline', {
      id: makeId_('EVT'), matterId: doc.matterId, date: today_(),
      type: 'Document', title: 'Document analyzed: ' + doc.name,
      details: 'AI extracted: ' + [
        (analysis.appointments||[]).length + ' appointments',
        (analysis.providers||[]).length + ' providers',
        (analysis.diagnoses||[]).length + ' diagnoses',
        (analysis.requirements||[]).length + ' requirements'
      ].filter(function(s){return !s.startsWith('0');}).join(', ') || 'key facts and dates',
      sourceId: documentId, createdAt: isoNow_()
    });

    logActivity_(doc.matterId, 'AI_ANALYZE', 'Document', documentId, doc.name);
    return analysis;
  } catch (e) {
    updateRow_('Documents', documentId, { analysisStatus: 'Error: ' + e.message, updatedAt: isoNow_() });
    throw e;
  }
}

function buildClaudeContentForFile_(fileId, mimeType, name) {
  const file = DriveApp.getFileById(fileId);
  const blob = file.getBlob();
  const mime = mimeType || blob.getContentType() || file.getMimeType();

  if (mime === 'application/pdf') {
    return [{ type:'document', source:{ type:'base64', media_type:'application/pdf', data: Utilities.base64Encode(blob.getBytes()) }, title: name || file.getName() }];
  }
  if (/^image\/(png|jpeg|gif|webp)$/.test(mime)) {
    return [{ type:'image', source:{ type:'base64', media_type:mime, data: Utilities.base64Encode(blob.getBytes()) } }];
  }

  const text = extractTextFromBlob_(blob, mime, name || file.getName());
  return [{ type:'text', text: 'DOCUMENT: ' + (name || file.getName()) + '\n\n' + text.slice(0, APP.MAX_TEXT_CHARS) }];
}

function extractTextFromBlob_(blob, mime, name) {
  mime = mime || blob.getContentType() || '';
  if (
    mime.indexOf('text/') === 0 ||
    ['application/json','application/xml','application/javascript','application/x-javascript','application/csv'].includes(mime)
  ) return blob.getDataAsString();

  const lower = String(name || '').toLowerCase();
  if (lower.endsWith('.docx')) return extractDocxText_(blob);
  if (lower.endsWith('.xlsx')) return extractXlsxText_(blob);
  if (['.csv','.html','.htm','.txt','.json','.xml','.md'].some(ext => lower.endsWith(ext))) return blob.getDataAsString();

  throw new Error('File type stored successfully, but text extraction is not supported for this format. Convert to PDF, DOCX, XLSX, CSV, HTML, TXT, or an image, then analyze.');
}

function extractDocxText_(blob) {
  const files  = Utilities.unzip(blob);
  const xmlBlob = files.find(b => b.getName() === 'word/document.xml');
  if (!xmlBlob) throw new Error('Could not read DOCX content.');
  return xmlToText_(xmlBlob.getDataAsString());
}

function extractXlsxText_(blob) {
  const files  = Utilities.unzip(blob);
  const shared = files.find(b => b.getName() === 'xl/sharedStrings.xml');
  const sharedStrings = shared ? extractSharedStrings_(shared.getDataAsString()) : [];
  const sheets = files.filter(b => /^xl\/worksheets\/sheet\d+\.xml$/.test(b.getName())).sort((a,b) => a.getName().localeCompare(b.getName()));

  const parts = sheets.map((sheetBlob, idx) => {
    const xml   = sheetBlob.getDataAsString();
    const rows  = [];
    const rowMs = xml.match(/<row[\s\S]*?<\/row>/g) || [];
    rowMs.slice(0,1000).forEach(rowXml => {
      const cells  = [];
      const cellMs = rowXml.match(/<c[\s\S]*?<\/c>/g) || [];
      cellMs.forEach(c => {
        const typeMatch   = c.match(/\bt="([^"]+)"/);
        const vMatch      = c.match(/<v>([\s\S]*?)<\/v>/);
        const inlineMatch = c.match(/<t[^>]*>([\s\S]*?)<\/t>/);
        let val = inlineMatch ? inlineMatch[1] : (vMatch ? vMatch[1] : '');
        if (typeMatch && typeMatch[1] === 's' && vMatch) val = sharedStrings[Number(vMatch[1])] || '';
        cells.push(decodeXml_(val));
      });
      rows.push(cells.join('\t'));
    });
    return 'SHEET ' + (idx + 1) + '\n' + rows.join('\n');
  });

  return parts.join('\n\n').slice(0, APP.MAX_TEXT_CHARS);
}

function extractSharedStrings_(xml) {
  const out = [];
  const si  = xml.match(/<si>[\s\S]*?<\/si>/g) || [];
  si.forEach(x => {
    const texts = x.match(/<t[^>]*>[\s\S]*?<\/t>/g) || [];
    out.push(texts.map(t => decodeXml_(t.replace(/<[^>]+>/g,''))).join(''));
  });
  return out;
}

function xmlToText_(xml) {
  return decodeXml_(
    xml.replace(/<w:tab\/>/g,'\t').replace(/<\/w:p>/g,'\n').replace(/<w:br\/>/g,'\n').replace(/<[^>]+>/g,'')
  ).replace(/\n{3,}/g,'\n\n').trim();
}

function decodeXml_(s) {
  return String(s||'').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"').replace(/&apos;/g,"'").replace(/&amp;/g,'&');
}

// ---------- MATTER-WIDE AI ORGANIZATION ----------
function analyzeMatter(matterId, applySuggestions) {
  var bundle = getMatterBundle(matterId);
  var m      = bundle.matter;

  var compact = {
    matter: {
      title:m.title, category:m.category, status:m.status, goal:m.goal,
      desiredResult:m.desiredResult, agency:m.agency, referenceNo:m.referenceNo,
      dueDate:m.dueDate, notes:m.notes
    },
    existingSections: bundle.sections.map(function(s){ return { title:s.title, parentId:s.parentId, issueStatus:s.issueStatus||'active' }; }),
    documents: bundle.documents.slice(0,30).map(function(d){ return { name:d.name, sourceType:d.sourceType, summary:d.summary||'(not analyzed)', analysisStatus:d.analysisStatus }; }),
    tasks:        bundle.tasks.map(function(t){ return { title:t.title, status:t.status, priority:t.priority, dueDate:t.dueDate, details:t.details }; }),
    requirements: bundle.requirements.map(function(r){ return { name:r.name, status:r.status, priority:r.priority, reason:r.reason }; }),
    timeline:     bundle.timeline.slice(0,40).map(function(e){ return { date:e.date, type:e.type, title:e.title, details:e.details }; })
  };

  var prompt = [
    'You are organizing a complicated personal bureaucracy/case matter.',
    'Use only the supplied record. Never invent deadlines, laws, facts, agencies, or requirements.',
    'Clearly distinguish supported facts from inferences and uncertainties.',
    'Return ONLY valid JSON, no markdown.',
    '',
    'IMPORTANT: If tasks exist and are 100% complete BUT no documents have been analyzed,',
    'set trackStatus to "Action Required" and note in currentSituation that no documents',
    'have been uploaded/analyzed yet — progress may be artificially inflated.',
    '',
    'CURRENT MATTER DATA:',
    JSON.stringify(compact),
    '',
    'Return this schema:',
    JSON.stringify({
      summary: '',
      currentSituation: '',
      completionEstimate: '0-100%',
      trackStatus: 'On Track|Waiting|Needs Attention|Urgent|Blocked|Action Required',
      objective: '',
      rightNow: { title:'', details:'', dueDate:'', why:'', basis:'' },
      nextSteps: [{ order:1, title:'', details:'', dueDate:'', dependsOn:'' }],
      missingItems: [{ name:'', status:'Missing|Unverified', whyNeeded:'', howToGet:'', blocking:false }],
      blockers: [{ title:'', whyBlocking:'', resolution:'' }],
      progress: { percent:0, completed:[''], open:[''] },
      issues: [{ title:'', description:'', issueLogic:'Explain the legal/procedural/practical reasoning behind why this is an issue and what risk it represents', subsections:[{ title:'', description:'' }] }],
      requirements: [{ name:'', status:'Required|Recommended|Possibly Required|Complete|Missing', priority:'High|Normal|Low', reason:'' }],
      nextActions: [{ title:'', details:'', priority:'High|Normal|Low', dueDate:'' }],
      deadlines: [{ date:'', title:'', basis:'', confidence:'High|Medium|Low' }],
      contradictions: [{ issue:'', evidenceA:'', evidenceB:'', explanation:'' }],
      questions: ['targeted clarifying question'],
      recommendations: [{ title:'', reason:'', priority:'High|Normal|Low' }],
      bestPractices: [{ title:'', reason:'' }],
      followUpPlan: { waitingOn:'', followUpDate:'', trigger:'', action:'' },
      notNeededYet: [{ item:'', reason:'' }],
      desiredResultAssessment: ''
    })
  ].join('\n');

  var aiText   = callClaude_([{ type:'text', text:prompt }], systemPrompt_(), 5500);
  var analysis = parseJsonFromAi_(aiText);

  appendRow_('AIAnalysis', {
    id:makeId_('AI'), matterId:matterId, type:'Matter Analysis',
    prompt:safeCell_(prompt, 12000), responseJson:safeJsonCell_(analysis), createdAt:isoNow_()
  });

  // Timeline event for AI analysis run
  appendRow_('Timeline', {
    id: makeId_('EVT'), matterId: matterId, date: today_(),
    type: 'AI', title: 'AI analysis run',
    details: 'Get My Next Steps completed. Status: ' + (analysis.trackStatus || 'assessed') + '. Progress: ' + (analysis.completionEstimate || ''),
    sourceId: 'AI', createdAt: isoNow_()
  });

  if (applySuggestions) applyMatterSuggestions_(matterId, analysis);
  logActivity_(matterId, 'AI_ORGANIZE', 'Matter', matterId, 'Matter-wide AI analysis');
  return analysis;
}

function applyMatterSuggestions_(matterId, analysis) {
  (analysis.issues || []).slice(0,15).forEach(issue => {
    const parent = ensureNamedSection_(matterId, issue.title, '');
    if (issue.description) updateRow_('Sections', parent.id, { description:issue.description, updatedAt:isoNow_() });
    (issue.subsections || []).slice(0,10).forEach(sub => {
      ensureNamedSection_(matterId, sub.title, parent.id, sub.description || '');
    });
  });
  (analysis.requirements || []).slice(0,30).forEach(r => {
    upsertRequirement_(matterId, '', r.name, r.status||'Possibly Required', r.priority||'Normal', r.reason||'', 'AI');
  });
  (analysis.nextActions || []).slice(0,20).forEach(a => {
    ensureTaskByTitle_(matterId, { title:a.title, details:a.details||'', priority:a.priority||'Normal', dueDate:cleanDate_(a.dueDate), status:'Open' });
  });
  (analysis.deadlines || []).slice(0,20).forEach(d => {
    if (d.date) appendTimelineUnique_(matterId, d.date, 'Deadline', d.title||'Deadline', d.basis||'', 'AI');
  });
}

function askMatterAI(matterId, question) {
  if (!String(question || '').trim()) throw new Error('Enter a question.');
  const bundle = getMatterBundle(matterId);
  const compact = {
    matter:       bundle.matter,
    sections:     bundle.sections.map(s => ({ title:s.title, description:s.description })),
    documents:    bundle.documents.slice(0,30).map(d => ({ name:d.name, summary:d.summary, analysisStatus:d.analysisStatus })),
    tasks:        bundle.tasks.map(t => ({ title:t.title, status:t.status, dueDate:t.dueDate, details:t.details })),
    requirements: bundle.requirements,
    timeline:     bundle.timeline.slice(0,30)
  };

  const prompt =
    'Answer the user question using ONLY this matter record. If evidence is missing, say exactly what is missing. ' +
    'Separate FACT, INFERENCE, and UNVERIFIED information when useful.\n\n' +
    'MATTER RECORD:\n' + JSON.stringify(compact) + '\n\nUSER QUESTION:\n' + question;

  const answer = callClaude_([{ type:'text', text:prompt }], systemPrompt_(), 3500);
  appendRow_('AIAnalysis', {
    id:makeId_('AI'), matterId, type:'Question',
    prompt:safeCell_(question,12000), responseJson:safeCell_(answer,APP.MAX_AI_JSON_CHARS), createdAt:isoNow_()
  });
  return { answer };
}

// ---------- GMAIL RELATED SEARCH / AI REVIEW ----------
function scanGmailForMatter(matterId) {
  const matter = getById_('Matters', matterId);
  if (!matter) throw new Error('Matter not found.');

  const terms = [];
  if (matter.referenceNo) terms.push('"' + matter.referenceNo.replace(/"/g,'') + '"');
  if (matter.title)       terms.push('"' + matter.title.replace(/"/g,'') + '"');
  if (matter.agency)      terms.push('"' + matter.agency.replace(/"/g,'') + '"');
  if (!terms.length) throw new Error('Add a reference number, title, or agency to search Gmail.');

  const seen = {};
  let threads = [];
  terms.slice(0,3).forEach(term => {
    GmailApp.search('newer_than:2y ' + term, 0, 20).forEach(th => {
      if (!seen[th.getId()]) { seen[th.getId()] = true; threads.push(th); }
    });
  });

  const messages = [];
  threads.slice(0,20).forEach(th => {
    th.getMessages().slice(-5).forEach(msg => {
      messages.push({
        id: msg.getId(), threadId: th.getId(),
        from: msg.getFrom(), to: msg.getTo(),
        subject: msg.getSubject(), date: msg.getDate().toISOString(),
        snippet: msg.getPlainBody().replace(/\s+/g,' ').slice(0,1400)
      });
    });
  });

  messages.sort((a,b) => b.date.localeCompare(a.date));
  return messages.slice(0,40);
}

function analyzeGmailForMatter(matterId) {
  const messages = scanGmailForMatter(matterId);
  if (!messages.length) return { summary:'No related Gmail messages found.', messages:[] };

  const matter = getById_('Matters', matterId);
  const prompt = [
    'Analyze these Gmail messages for the matter below.',
    'Matter: ' + matter.title,
    'Goal: ' + (matter.goal || ''),
    'Desired result: ' + (matter.desiredResult || ''),
    '',
    'Identify: what responses were received, unanswered questions, commitments, dates, missing responses, and recommended follow-up.',
    'Do not invent facts. Return ONLY JSON.',
    JSON.stringify({
      statusSummary:'', responsesReceived:[{ subject:'', date:'', whatItAnswered:'' }],
      unansweredItems:[''], commitments:[{ who:'', commitment:'', date:'' }],
      followUpNeeded:true, suggestedFollowUpDate:'', suggestedFollowUpReason:'', questions:['']
    }),
    '',
    'MESSAGES:',
    JSON.stringify(messages)
  ].join('\n');

  const text   = callClaude_([{ type:'text', text:prompt }], systemPrompt_(), 4000);
  const result = parseJsonFromAi_(text);
  appendRow_('AIAnalysis', {
    id:makeId_('AI'), matterId, type:'Gmail Review',
    prompt:'Related Gmail review', responseJson:safeJsonCell_(result), createdAt:isoNow_()
  });
  return result;
}

// ---------- AI GMAIL DRAFT ----------
function createAiGmailDraft(data) {
  if (!data || !data.matterId || !String(data.to || '').trim()) throw new Error('Recipient email is required.');
  const bundle      = getMatterBundle(data.matterId);
  const selectedIds = Array.isArray(data.documentIds) ? data.documentIds : [];
  const docs        = bundle.documents.filter(d => selectedIds.includes(d.id));

  const prompt = [
    'Draft a professional, warm, clear email for this personal matter.',
    'Do not invent facts. Do not make legal claims unless explicitly present in the matter record.',
    'The email should be easy for a busy recipient to process.',
    'Return ONLY JSON: {"subject":"...","body":"plain text body"}',
    '',
    'MATTER:',
    JSON.stringify({
      title:bundle.matter.title, goal:bundle.matter.goal,
      desiredResult:bundle.matter.desiredResult, agency:bundle.matter.agency,
      referenceNo:bundle.matter.referenceNo, notes:bundle.matter.notes
    }),
    '',
    'PURPOSE:',
    data.purpose || 'Submit information and request the next action.',
    '',
    'DOCUMENTS TO ATTACH:',
    JSON.stringify(docs.map(d => ({ name:d.name, summary:d.summary })))
  ].join('\n');

  const ai      = parseJsonFromAi_(callClaude_([{ type:'text', text:prompt }], systemPrompt_(), 2500));
  const subject  = String(ai.subject || ('Regarding ' + bundle.matter.title)).slice(0,250);
  const body     = String(ai.body || '');
  const htmlBody = buildCorrespondenceHtml_(bundle.matter, body);
  const attachments = docs.filter(d => d.driveFileId).map(d => DriveApp.getFileById(d.driveFileId).getBlob());

  const draft = GmailApp.createDraft(String(data.to).trim(), subject, body, { htmlBody, attachments });
  logActivity_(data.matterId, 'DRAFT_EMAIL', 'GmailDraft', draft.getId(), subject);
  return { draftId:draft.getId(), subject, body };
}

function buildCorrespondenceHtml_(matter, body) {
  const bodyHtml = escapeHtml_(body).replace(/\n\n/g,'</p><p>').replace(/\n/g,'<br>');
  return [
    '<div style="margin:0;padding:24px;background:#f4f7fb;font-family:Arial,sans-serif;color:#1d2939">',
    '<div style="max-width:680px;margin:0 auto;background:#ffffff;border:1px solid #e4e7ec;border-radius:18px;overflow:hidden">',
    '<div style="background:#172554;padding:26px 30px;color:#fff">',
    '<div style="font-size:12px;letter-spacing:1.5px;text-transform:uppercase;opacity:.8">', escapeHtml_(APP.NAME), '</div>',
    '<div style="font-size:24px;font-weight:700;margin-top:8px">', escapeHtml_(matter.title), '</div>',
    matter.referenceNo ? '<div style="margin-top:8px;font-size:13px;opacity:.85">Reference: '+escapeHtml_(matter.referenceNo)+'</div>' : '',
    '</div>',
    '<div style="padding:30px;line-height:1.65;font-size:15px"><p>',bodyHtml,'</p></div>',
    '</div></div>'
  ].join('');
}


// ---------- ISSUE MANAGEMENT (v1.3.0) ----------

function resolveIssue(sectionId, note) {
  var section = getById_('Sections', sectionId);
  if (!section) throw new Error('Issue not found.');

  updateRow_('Sections', sectionId, {
    issueStatus: 'resolved',
    description: (section.description || '') + (note ? '\n\n[RESOLVED] ' + clean_(note) : '\n\n[RESOLVED]'),
    updatedAt: isoNow_()
  });

  appendRow_('Timeline', {
    id: makeId_('EVT'), matterId: section.matterId, date: today_(),
    type: 'Issue', title: 'Issue resolved: ' + section.title,
    details: note || 'Marked as resolved.',
    sourceId: sectionId, createdAt: isoNow_()
  });

  logActivity_(section.matterId, 'RESOLVE', 'Section', sectionId, section.title);
  return { ok: true };
}

function dismissIssue(sectionId, reason) {
  var section = getById_('Sections', sectionId);
  if (!section) throw new Error('Issue not found.');

  updateRow_('Sections', sectionId, {
    issueStatus: 'non_issue',
    description: (section.description || '') + '\n\n[NON-ISSUE] ' + clean_(reason || 'Dismissed by user.'),
    updatedAt: isoNow_()
  });

  appendRow_('Timeline', {
    id: makeId_('EVT'), matterId: section.matterId, date: today_(),
    type: 'Issue', title: 'Issue dismissed: ' + section.title,
    details: reason || 'Marked as non-issue.',
    sourceId: sectionId, createdAt: isoNow_()
  });

  logActivity_(section.matterId, 'DISMISS', 'Section', sectionId, reason || 'non-issue');
  return { ok: true };
}

function reactivateIssue(sectionId) {
  var section = getById_('Sections', sectionId);
  if (!section) throw new Error('Issue not found.');
  updateRow_('Sections', sectionId, { issueStatus: 'active', updatedAt: isoNow_() });
  logActivity_(section.matterId, 'REACTIVATE', 'Section', sectionId, section.title);
  return { ok: true };
}

function getIssueDetail(sectionId) {
  var section = getById_('Sections', sectionId);
  if (!section) throw new Error('Issue not found.');

  var matter  = getById_('Matters', section.matterId);

  // Check if the section already has stored logic
  if (section.issueLogic && String(section.issueLogic).length > 30) {
    return { logic: section.issueLogic, cached: true };
  }

  var prompt =
    'Explain in plain language why "' + section.title + '" is a significant issue for this matter.\n' +
    'Matter: ' + matter.title + '\n' +
    'Goal: ' + (matter.goal || '') + '\n' +
    'Issue description: ' + (section.description || '') + '\n\n' +
    'Provide:\n' +
    '1. What risk this issue represents (legal, procedural, financial, practical)\n' +
    '2. What could go wrong if it is not addressed\n' +
    '3. What evidence would resolve or close this issue\n' +
    '4. Whether it is likely blocking other steps\n\n' +
    'Write in plain language as if explaining to someone managing this themselves. 3-5 sentences maximum.';

  var logic = callClaude_([{ type:'text', text:prompt }], systemPrompt_(), 600);

  // Cache the explanation in the section record
  updateRow_('Sections', sectionId, { issueLogic: safeCell_(logic, 2000), updatedAt: isoNow_() });

  return { logic: logic, cached: false };
}

function markRequirementComplete(requirementId, note) {
  var req = getById_('Requirements', requirementId);
  if (!req) throw new Error('Requirement not found.');

  updateRow_('Requirements', requirementId, {
    status: 'Complete',
    reason: (req.reason || '') + (note ? '\n[COMPLETED] ' + clean_(note) : '\n[COMPLETED]'),
    updatedAt: isoNow_()
  });

  appendRow_('Timeline', {
    id: makeId_('EVT'), matterId: req.matterId, date: today_(),
    type: 'Requirement', title: 'Requirement met: ' + req.name,
    details: note || 'Marked complete.',
    sourceId: requirementId, createdAt: isoNow_()
  });

  logActivity_(req.matterId, 'COMPLETE_REQ', 'Requirement', requirementId, req.name);
  return { ok: true };
}

function getRequirementStats(matterId) {
  var reqs = getRows_('Requirements').filter(function(r){ return r.matterId === matterId; });
  var total    = reqs.length;
  var complete = reqs.filter(function(r){ return /complete/i.test(r.status||''); }).length;
  var missing  = reqs.filter(function(r){ return /missing/i.test(r.status||''); }).length;
  var required = reqs.filter(function(r){ return r.status === 'Required'; }).length;
  var score    = total > 0 ? Math.round((complete / total) * 100) : 0;
  return { total:total, complete:complete, missing:missing, required:required, score:score };
}

function exportRequirementsChecklist(matterId) {
  var matter = getById_('Matters', matterId);
  var reqs   = getRows_('Requirements').filter(function(r){ return r.matterId === matterId; });
  var lines  = [
    'REQUIREMENTS CHECKLIST',
    matter.title,
    'Generated: ' + today_(),
    '─'.repeat(60)
  ];

  var grouped = { Required:[], Recommended:[], 'Possibly Required':[], Complete:[], Missing:[] };
  reqs.forEach(function(r) {
    var grp = r.status || 'Other';
    if (!grouped[grp]) grouped[grp] = [];
    grouped[grp].push(r);
  });

  Object.keys(grouped).forEach(function(grp) {
    if (!grouped[grp].length) return;
    lines.push('\n' + grp.toUpperCase());
    grouped[grp].forEach(function(r) {
      var checkbox = /complete/i.test(r.status) ? '[✓]' : '[ ]';
      lines.push(checkbox + ' ' + r.name);
      if (r.reason) lines.push('    → ' + r.reason);
    });
  });

  lines.push('\n' + '─'.repeat(60));
  lines.push('Total: ' + reqs.length + ' | Complete: ' + reqs.filter(function(r){ return /complete/i.test(r.status||''); }).length);

  return { text: lines.join('\n'), filename: sanitizeFileName_(matter.title) + '_Requirements_Checklist.txt' };
}


// ---------- EMAIL WATCH (v1.4.0) ----------
/**
 * Save (create or update) an email watch rule for a matter.
 * A watch matches emails from a specific sender and/or containing keywords.
 */
function saveEmailWatch(data) {
  if (!data || !data.matterId) throw new Error('Matter is required.');
  if (!String(data.sender||'').trim() && !String(data.keywords||'').trim()) {
    throw new Error('Enter a sender email/name or keywords to watch for.');
  }
  var now = isoNow_();
  if (data.id) {
    return updateRow_('EmailWatches', data.id, {
      label: clean_(data.label), sender: clean_(data.sender),
      keywords: clean_(data.keywords), updatedAt: now
    });
  }
  var rec = {
    id: makeId_('EW'), matterId: data.matterId,
    label: clean_(data.label), sender: clean_(data.sender),
    keywords: clean_(data.keywords), lastScanAt: '',
    createdAt: now, updatedAt: now
  };
  appendRow_('EmailWatches', rec);
  logActivity_(data.matterId, 'CREATE', 'EmailWatch', rec.id, rec.label || rec.sender || rec.keywords);
  return rec;
}

function deleteEmailWatch(watchId) {
  var w = getById_('EmailWatches', watchId);
  if (w) logActivity_(w.matterId, 'DELETE', 'EmailWatch', watchId, w.label || w.sender);
  deleteRowById_('EmailWatches', watchId);
  return { ok: true };
}

/**
 * Scan Gmail using this matter's watch rules. Returns matching messages
 * (newest first) with attachment names, ready to import.
 */
function scanWatchedEmails(matterId) {
  var watches = getRows_('EmailWatches').filter(function(w){ return w.matterId === matterId; });
  if (!watches.length) throw new Error('Add at least one watch rule first — a sender or keywords to look for.');

  var seen = {}, results = [];
  watches.forEach(function(w) {
    var q = 'newer_than:1y ';
    if (w.sender)   q += 'from:(' + String(w.sender).replace(/["()]/g,'') + ') ';
    if (w.keywords) q += '"' + String(w.keywords).replace(/"/g,'') + '"';
    var threads = [];
    try { threads = GmailApp.search(q, 0, 15); } catch(e) {}
    threads.forEach(function(th) {
      th.getMessages().slice(-3).forEach(function(msg) {
        var id = msg.getId();
        if (seen[id]) return;
        seen[id] = true;
        results.push({
          id: id,
          watchLabel: w.label || w.sender || w.keywords,
          from: msg.getFrom(),
          subject: msg.getSubject() || '(no subject)',
          date: msg.getDate().toISOString(),
          snippet: msg.getPlainBody().replace(/\s+/g,' ').slice(0, 300),
          attachments: msg.getAttachments().map(function(a){ return a.getName(); })
        });
      });
    });
    try { updateRow_('EmailWatches', w.id, { lastScanAt: isoNow_() }); } catch(e) {}
  });

  results.sort(function(a,b){ return b.date.localeCompare(a.date); });
  return results.slice(0, 30);
}

/**
 * Import one email into the matter:
 * 1) Saves the email body as a document
 * 2) Imports all attachments as documents
 * 3) AI reads the email against open tasks + requirements and auto-completes
 *    the ones this email satisfies; detected dates/appointments go to timeline
 */
function importEmailToMatter(matterId, messageId) {
  var matter = getById_('Matters', matterId);
  if (!matter) throw new Error('Matter not found.');
  var msg = GmailApp.getMessageById(messageId);
  if (!msg) throw new Error('Email not found.');

  var folder   = getMatterFolder_(matter);
  var imported = [];

  // 1) Email body as document
  var bodyName = sanitizeFileName_('Email - ' + (msg.getSubject() || 'No subject')).slice(0, 90) + '.html';
  var bodyFile = folder.createFile(Utilities.newBlob(msg.getBody() || msg.getPlainBody(), 'text/html', bodyName));
  createDocumentRecord_({
    matterId: matterId, sectionId: '', name: bodyName, mimeType: 'text/html',
    sourceType: 'Email Import', sourceUrl: '',
    driveFileId: bodyFile.getId(), driveUrl: bodyFile.getUrl(), status: 'Stored'
  });
  imported.push(bodyName);

  // 2) Attachments as documents
  msg.getAttachments().forEach(function(att) {
    try {
      var f = folder.createFile(att.copyBlob());
      createDocumentRecord_({
        matterId: matterId, sectionId: '', name: att.getName(), mimeType: att.getContentType(),
        sourceType: 'Email Attachment', sourceUrl: '',
        driveFileId: f.getId(), driveUrl: f.getUrl(), status: 'Stored'
      });
      imported.push(att.getName());
    } catch(e) {}
  });

  // 3) AI: what does this email satisfy?
  var applied = { tasksCompleted: [], requirementsMet: [] };
  var analysis = null;
  try {
    var bundle    = getMatterBundle(matterId);
    var openTasks = bundle.tasks.filter(function(t){ return t.status !== 'Completed'; })
                      .map(function(t){ return t.title; });
    var openReqs  = bundle.requirements.filter(function(r){ return !/complete/i.test(r.status||''); })
                      .map(function(r){ return r.name; });

    var emailText = ('FROM: ' + msg.getFrom() + '\nSUBJECT: ' + msg.getSubject() +
                     '\nDATE: ' + msg.getDate() + '\nATTACHMENTS: ' +
                     msg.getAttachments().map(function(a){return a.getName();}).join(', ') +
                     '\n\n' + msg.getPlainBody()).slice(0, 20000);

    var prompt = [
      'An email was imported into a personal matter-management app.',
      'Matter: ' + matter.title,
      'Goal: ' + (matter.goal || ''),
      '',
      'OPEN TASKS: ' + JSON.stringify(openTasks),
      'OPEN REQUIREMENTS: ' + JSON.stringify(openReqs),
      '',
      'Read the email and decide, conservatively, which open tasks and requirements',
      'this email (or its attachments) actually SATISFIES. Only include exact matches',
      'from the lists above — copy the titles verbatim. Do not guess.',
      'Also extract any appointments/deadlines/commitments with dates.',
      'Return ONLY JSON:',
      JSON.stringify({
        completedTaskTitles: ['exact title from OPEN TASKS list'],
        satisfiedRequirements: ['exact name from OPEN REQUIREMENTS list'],
        appointments: [{ date:'YYYY-MM-DD', title:'', details:'' }],
        deadlines: [{ date:'YYYY-MM-DD', title:'', basis:'' }],
        commitments: [{ who:'', commitment:'', dueDate:'' }],
        keyInfo: 'one-paragraph summary of what this email provides'
      }),
      '',
      'EMAIL:',
      emailText
    ].join('\n');

    analysis = parseJsonFromAi_(callClaude_([{ type:'text', text: prompt }], systemPrompt_(), 2500));

    // Auto-complete matched tasks
    (analysis.completedTaskTitles || []).forEach(function(title) {
      var t = bundle.tasks.find(function(x){ return x.status !== 'Completed' && normalize_(x.title) === normalize_(title); });
      if (t) { setTaskStatus(t.id, 'Completed'); applied.tasksCompleted.push(t.title); }
    });

    // Auto-complete matched requirements
    (analysis.satisfiedRequirements || []).forEach(function(name) {
      var r = bundle.requirements.find(function(x){ return !/complete/i.test(x.status||'') && normalize_(x.name) === normalize_(name); });
      if (r) { markRequirementComplete(r.id, 'Satisfied by email: ' + (msg.getSubject()||'')); applied.requirementsMet.push(r.name); }
    });

    // Appointments + deadlines to timeline
    (analysis.appointments || []).filter(function(a){ return a.date; }).slice(0,6).forEach(function(a) {
      appendTimelineUnique_(matterId, a.date, 'Appointment', a.title || 'Appointment', a.details || 'From email import', messageId);
    });
    (analysis.deadlines || []).filter(function(d){ return d.date; }).slice(0,6).forEach(function(d) {
      appendTimelineUnique_(matterId, d.date, 'Deadline', d.title || 'Deadline', d.basis || 'From email import', messageId);
    });
  } catch(e) {
    // AI unavailable (no key etc.) — documents are still imported
  }

  // Timeline event for the import itself
  appendRow_('Timeline', {
    id: makeId_('EVT'), matterId: matterId, date: today_(),
    type: 'Document', title: 'Email imported: ' + (msg.getSubject() || 'No subject').slice(0,80),
    details: imported.length + ' file(s) saved' +
      (applied.tasksCompleted.length ? ' · ' + applied.tasksCompleted.length + ' task(s) auto-completed' : '') +
      (applied.requirementsMet.length ? ' · ' + applied.requirementsMet.length + ' requirement(s) met' : ''),
    sourceId: messageId, createdAt: isoNow_()
  });

  logActivity_(matterId, 'EMAIL_IMPORT', 'Document', messageId, msg.getSubject() || '');
  return { imported: imported, applied: applied, keyInfo: (analysis && analysis.keyInfo) || '' };
}


// ---------- DATABASE RECOVERY (v1.4.0) ----------
/**
 * Lists every "MatterMind AI Database" spreadsheet in the user's Drive,
 * with matter counts, so the user can reconnect data after a project change.
 */
function findExistingDatabases() {
  var files = DriveApp.getFilesByName(APP.DB_NAME);
  var current = PropertiesService.getScriptProperties().getProperty('DB_SHEET_ID');
  var out = [];
  while (files.hasNext()) {
    var f = files.next();
    var info = {
      id: f.getId(),
      url: f.getUrl(),
      updated: f.getLastUpdated().toISOString(),
      current: f.getId() === current,
      matters: 0
    };
    try {
      var ss = SpreadsheetApp.openById(f.getId());
      var sh = ss.getSheetByName('Matters');
      info.matters = sh ? Math.max(0, sh.getLastRow() - 1) : 0;
    } catch(e) {}
    out.push(info);
  }
  out.sort(function(a,b){ return (b.matters - a.matters) || b.updated.localeCompare(a.updated); });
  return out;
}

/**
 * Points this project at an existing MatterMind database spreadsheet.
 * All matters, tasks, documents, and history in that sheet come back instantly.
 */
function useDatabase(spreadsheetId) {
  var ss = SpreadsheetApp.openById(spreadsheetId); // throws if invalid/no access
  PropertiesService.getScriptProperties().setProperty('DB_SHEET_ID', ss.getId());
  DB_MEMO_ = null; SHEET_MEMO_ = {};
  ensureDatabase_(); // adds any new schema columns (issueStatus, EmailWatches, etc.)
  logActivity_('', 'RECOVER_DB', 'App', ss.getId(), 'Switched to existing database');
  return getBootstrap();
}

// ---------- REMINDER ENGINE ----------
function installReminderEngine() { ensureReminderTrigger_(); return { ok:true, installed:hasReminderTrigger_() }; }

function removeReminderEngine() {
  ScriptApp.getProjectTriggers().forEach(t => {
    if (t.getHandlerFunction() === 'runReminderEngine') ScriptApp.deleteTrigger(t);
  });
  return { ok:true, installed:false };
}

function ensureReminderTrigger_() {
  if (!hasReminderTrigger_()) {
    ScriptApp.newTrigger('runReminderEngine').timeBased().everyHours(APP.REMINDER_HOURS).create();
  }
}

function hasReminderTrigger_() {
  return ScriptApp.getProjectTriggers().some(t => t.getHandlerFunction() === 'runReminderEngine');
}

function runReminderEngine() {
  ensureApp_();
  const tasks     = getRows_('Tasks').filter(t => t.status !== 'Completed' && t.matterId);
  const matters   = getRows_('Matters');
  const matterMap = {};
  matters.forEach(m => matterMap[m.id] = m);

  const globalEmail = getSetting_('reminderEmail');
  const sent = [];

  tasks.forEach(task => {
    const matter = matterMap[task.matterId];
    if (!matter || matter.status === 'Archived') return; // pause reminders for archived matters
    const okMail = /^[^@\s]+@[^@\s]+\.[^@\s]+$/; // an old step may hold a mistyped address; use the saved one instead
    const email = okMail.test(task.reminderEmail) ? task.reminderEmail : globalEmail;
    if (!okMail.test(email)) return;

    if (task.snoozeUntil && task.snoozeUntil > today_()) return;
    const stage = getReminderStage_(task);
    if (!stage || task.lastReminderKey === stage.key) return;

    try { sendReminderEmail_(email, matter, task, stage); }
    catch (err) { Logger.log('Reminder not sent for ' + task.id + ': ' + err); return; } // one failure must not stop the rest
    updateRow_('Tasks', task.id, { lastReminderKey:stage.key, lastReminderAt:isoNow_(), updatedAt:isoNow_() });
    sent.push({ taskId:task.id, email, stage:stage.label });
  });

  return { sent };
}

function getReminderStage_(task) {
  const today = startOfDay_(new Date());

  if (task.reminderDate) {
    const custom = startOfDay_(new Date(task.reminderDate + 'T12:00:00'));
    if (today >= custom && !task.lastReminderKey) {
      return { key:'CUSTOM-' + task.reminderDate, label:'Reminder', urgency:'ACTION' };
    }
  }

  if (!task.dueDate) return null;
  const due  = startOfDay_(new Date(task.dueDate + 'T12:00:00'));
  const days = Math.round((due - today) / 86400000);

  if (APP.REMINDER_STAGES.includes(days)) {
    return {
      key:     'DUE-' + days,
      label:   days === 0 ? 'Due today' : 'Due in ' + days + ' day' + (days === 1 ? '' : 's'),
      urgency: days <= 1 ? 'URGENT' : (days <= 3 ? 'SOON' : 'UPCOMING')
    };
  }

  if (days < 0 && String(task.lastReminderKey || '').indexOf('OVERDUE') !== 0) {
    return { key:'OVERDUE', label:'Overdue by ' + Math.abs(days) + ' day' + (Math.abs(days) === 1 ? '' : 's'), urgency:'OVERDUE' };
  }

  return null;
}

function sendTestReminder(email) {
  email = String(email || getSetting_('reminderEmail') || '').trim();
  if (!email) throw new Error('Enter a reminder email first.');
  const matter = { id:'MAT-DEMO', title:'Sample Matter', category:'Personal Administration', desiredResult:'Complete the submission and receive written confirmation.', referenceNo:'DEMO-123' };
  const task   = { id:'TASK-DEMO', title:'Submit requested documents', details:'Review the checklist, attach the remaining records, and request written confirmation of receipt.', priority:'High', dueDate: Utilities.formatDate(new Date(Date.now()+86400000), Session.getScriptTimeZone(), 'yyyy-MM-dd') };
  sendReminderEmail_(email, matter, task, { label:'Due tomorrow', urgency:'URGENT' });
  return { ok:true, email };
}

function sendReminderEmail_(to, matter, task, stage) {
  const subject = (stage.urgency === 'OVERDUE' ? 'OVERDUE: ' : 'Reminder: ') + task.title + ' — ' + matter.title;
  const plain   = [
    APP.NAME + ' Reminder', '', matter.title,
    matter.referenceNo ? 'Reference: ' + matter.referenceNo : '',
    'Task: ' + task.title, task.dueDate ? 'Due: ' + task.dueDate : '',
    'Status: ' + stage.label, '', task.details || '',
    '', matter.desiredResult ? 'Desired result: ' + matter.desiredResult : ''
  ].filter(Boolean).join('\n');

  MailApp.sendEmail({
    to, subject: subject.slice(0,250), body: plain, htmlBody: buildReminderHtml_(matter, task, stage),
    name: getSetting_('senderName') || APP.NAME
  });
  logActivity_(matter.id, 'REMINDER_SENT', 'Task', task.id, stage.label + ' to ' + to);
}

function buildReminderHtml_(matter, task, stage) {
  const appUrl       = MM2.APP_URL + (matter.id === 'MAT-DEMO' ? '' : '#m=' + matter.id);
  const dueText      = task.dueDate ? formatFriendlyDate_(task.dueDate) : 'No date set';
  const urgencyColor = stage.urgency === 'OVERDUE' ? '#b42318' : stage.urgency === 'URGENT' ? '#b54708' : '#3538cd';

  return [
    '<!doctype html><html><body style="margin:0;padding:0;background:#eef2f7">',
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#eef2f7;padding:28px 12px">',
    '<tr><td align="center">',
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:680px;background:#ffffff;border-radius:22px;overflow:hidden;border:1px solid #e4e7ec">',
    '<tr><td style="background:#101828;padding:28px 32px;color:#ffffff">',
    '<div style="font-family:Arial,sans-serif;font-size:12px;letter-spacing:1.7px;text-transform:uppercase;color:#c7d7fe">',escapeHtml_(APP.NAME),'</div>',
    '<div style="font-family:Arial,sans-serif;font-size:27px;line-height:1.2;font-weight:700;margin-top:8px">Action Reminder</div>',
    '</td></tr>',
    '<tr><td style="padding:30px 32px 8px;font-family:Arial,sans-serif;color:#101828">',
    '<span style="display:inline-block;padding:7px 11px;border-radius:999px;background:',urgencyColor,';color:#fff;font-size:11px;font-weight:700;letter-spacing:.7px">',escapeHtml_(stage.label.toUpperCase()),'</span>',
    '<h1 style="font-size:23px;line-height:1.3;margin:18px 0 8px">',escapeHtml_(task.title),'</h1>',
    '<div style="font-size:15px;color:#475467;margin-bottom:24px">',escapeHtml_(matter.title),'</div>',
    '</td></tr>',
    '<tr><td style="padding:0 32px 28px;font-family:Arial,sans-serif">',
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f8fafc;border:1px solid #eaecf0;border-radius:14px">',
    '<tr><td style="padding:18px 20px;border-bottom:1px solid #eaecf0">',
    '<div style="font-size:11px;text-transform:uppercase;letter-spacing:1px;color:#667085;font-weight:700">Due date</div>',
    '<div style="font-size:17px;font-weight:700;color:#101828;margin-top:5px">',escapeHtml_(dueText),'</div>',
    '</td></tr>',
    matter.referenceNo ? '<tr><td style="padding:18px 20px;border-bottom:1px solid #eaecf0"><div style="font-size:11px;text-transform:uppercase;letter-spacing:1px;color:#667085;font-weight:700">Reference</div><div style="font-size:15px;color:#101828;margin-top:5px">'+escapeHtml_(matter.referenceNo)+'</div></td></tr>' : '',
    '<tr><td style="padding:18px 20px">',
    '<div style="font-size:11px;text-transform:uppercase;letter-spacing:1px;color:#667085;font-weight:700">Next step</div>',
    '<div style="font-size:15px;line-height:1.6;color:#344054;margin-top:5px">',escapeHtml_(task.details||'Open the matter, review the task, and complete the next required action.'),'</div>',
    '</td></tr></table>',
    matter.desiredResult ? '<div style="margin-top:20px;padding:17px 18px;border-left:4px solid #6172f3;background:#eef4ff;border-radius:8px"><div style="font-size:11px;text-transform:uppercase;letter-spacing:1px;color:#3538cd;font-weight:700">Desired result</div><div style="font-size:14px;line-height:1.55;color:#344054;margin-top:6px">'+escapeHtml_(matter.desiredResult)+'</div></div>' : '',
    appUrl ? '<div style="text-align:center;margin-top:26px"><a href="'+escapeHtml_(appUrl)+'" style="display:inline-block;background:#3538cd;color:#ffffff;text-decoration:none;padding:13px 22px;border-radius:10px;font-weight:700;font-size:14px">Open MatterMind AI</a></div>' : '',
    '<div style="text-align:center;color:#98a2b3;font-size:11px;line-height:1.5;margin-top:28px">This reminder was generated from your personal MatterMind AI task list.</div>',
    '</td></tr></table>',
    '</td></tr></table></body></html>'
  ].join('');
}

// ---------- REQUIREMENTS / TIMELINE HELPERS ----------
function upsertRequirement_(matterId, sectionId, name, status, priority, reason, sourceId) {
  name = clean_(name);
  if (!name) return null;
  const existing = getRows_('Requirements').find(r => r.matterId === matterId && normalize_(r.name) === normalize_(name));
  if (existing) {
    return updateRow_('Requirements', existing.id, {
      status: status || existing.status, priority: priority || existing.priority,
      reason: reason || existing.reason, sourceId: sourceId || existing.sourceId, updatedAt: isoNow_()
    });
  }
  const rec = {
    id:makeId_('REQ'), matterId, sectionId:sectionId||'', name,
    status:status||'Possibly Required', priority:priority||'Normal',
    reason:reason||'', sourceId:sourceId||'', createdAt:isoNow_(), updatedAt:isoNow_()
  };
  appendRow_('Requirements', rec);
  return rec;
}

function appendTimelineUnique_(matterId, date, type, title, details, sourceId) {
  const cleanDate = normalizeDetectedDate_(date);
  const exists = getRows_('Timeline').some(r =>
    r.matterId === matterId && normalize_(r.date) === normalize_(cleanDate) && normalize_(r.title) === normalize_(title)
  );
  if (exists) return null;
  const rec = {
    id:makeId_('EVT'), matterId, date:cleanDate, type:type||'Event',
    title:clean_(title), details:clean_(details), sourceId:sourceId||'', createdAt:isoNow_()
  };
  appendRow_('Timeline', rec);
  return rec;
}

function ensureTaskByTitle_(matterId, data) {
  const existing = getRows_('Tasks').find(t => t.matterId === matterId && normalize_(t.title) === normalize_(data.title));
  if (existing) return existing;
  return saveTask(Object.assign({ matterId }, data));
}

function ensureNamedSection_(matterId, title, parentId, description) {
  title = clean_(title);
  const existing = getRows_('Sections').find(s =>
    s.matterId === matterId && (s.parentId||'') === (parentId||'') && normalize_(s.title) === normalize_(title)
  );
  if (existing) return existing;
  return saveSection({ matterId, parentId:parentId||'', title, description:description||'', sortOrder:0 });
}

// ---------- CLAUDE ----------
function systemPrompt_() {
  return [
    'You are the reasoning layer of MatterMind AI, a personal bureaucracy and matter-management assistant.',
    'Your job is to organize messy information, identify requirements, missing items, contradictions, deadlines, and practical next steps.',
    'Never invent facts, laws, deadlines, agency rules, or document contents.',
    'When evidence is incomplete, mark it UNVERIFIED and ask a precise clarifying question.',
    'Distinguish FACT from AI_INFERENCE.',
    'For legal, medical, tax, benefits, compliance, or other high-stakes matters, describe uncertainty and recommend verification.',
    'Be concrete, structured, and action oriented.'
  ].join(' ');
}

function callClaude_(content, system, maxTokens) {
  const p   = PropertiesService.getScriptProperties();
  const key = p.getProperty('ANTHROPIC_API_KEY');
  if (!key) throw new Error('Anthropic API key is not configured. Open Settings and save it first.');

  const model   = resolveModel_();  // ← uses the fixed resolver, not a stale saved string
  const payload = {
    model,
    max_tokens: maxTokens || 3500,
    system:     system || systemPrompt_(),
    messages:   [{ role:'user', content }]
  };

  const response = UrlFetchApp.fetch(APP.ANTHROPIC_URL, {
    method:      'post',
    contentType: 'application/json',
    headers:     { 'x-api-key':key, 'anthropic-version':APP.ANTHROPIC_VERSION },
    payload:     JSON.stringify(payload),
    muteHttpExceptions: true
  });

  const code = response.getResponseCode();
  const text = response.getContentText();

  if (code < 200 || code >= 300) {
    let msg = text;
    try { const parsed = JSON.parse(text); msg = parsed.error?.message || text; } catch(e) {}
    throw new Error('Claude API error (' + code + '): ' + msg.slice(0,1000));
  }

  const json   = JSON.parse(text);
  const output = (json.content || []).filter(x => x.type === 'text').map(x => x.text).join('\n');
  if (!output) throw new Error('Claude returned no text output.');
  return output;
}

function testClaudeConnection() {
  const model  = resolveModel_();
  const text   = callClaude_([{ type:'text', text:'Reply with exactly: MatterMind AI connected' }], 'You are a connection test.', 40);
  return { ok:true, response:text, model, version:APP.VERSION };
}

function parseJsonFromAi_(text) {
  text = String(text || '').trim();
  try { return JSON.parse(text); } catch(e) {}

  const fenced = text.match(/```(?:json)?\s*([\s\S]*?)```/i);
  if (fenced) { try { return JSON.parse(fenced[1].trim()); } catch(e) {} }

  const first = text.indexOf('{');
  const last  = text.lastIndexOf('}');
  if (first >= 0 && last > first) { try { return JSON.parse(text.slice(first,last+1)); } catch(e) {} }

  throw new Error('AI returned a response that could not be parsed as JSON. Try the analysis again.');
}

// ---------- DATABASE ----------
function ensureDatabase_() {
  const p = PropertiesService.getScriptProperties();
  let id = p.getProperty('DB_SHEET_ID');
  let ss;

  if (id) ss = openDb_(id);
  if (!ss) { ss = SpreadsheetApp.create(APP.DB_NAME); p.setProperty('DB_SHEET_ID', ss.getId()); }

  Object.keys(SCHEMA).forEach(name => ensureSheet_(ss, name, SCHEMA[name]));
  return ss;
}

function ensureSheet_(ss, name, headers) {
  let sh = ss.getSheetByName(name);
  if (!sh) sh = ss.insertSheet(name);
  if (sh.getLastRow() === 0) {
    sh.getRange(1,1,1,headers.length).setValues([headers]);
    sh.setFrozenRows(1);
    sh.getRange(1,1,1,headers.length).setFontWeight('bold');
  } else {
    const current = sh.getRange(1,1,1,Math.max(sh.getLastColumn(),headers.length)).getValues()[0];
    headers.forEach((h,i) => { if (current[i] !== h) sh.getRange(1,i+1).setValue(h); });
  }
  return sh;
}

var DB_MEMO_ = null; // one open per run, instead of re-checking every sheet on every read
var SHEET_MEMO_ = {};
function getDb_() {
  if (DB_MEMO_) return DB_MEMO_;
  // The column check is slow, so it runs once per database and version, not on every tap.
  const p = PropertiesService.getScriptProperties(), id = p.getProperty('DB_SHEET_ID');
  const mark = id + '|' + APP.VERSION;
  if (id && p.getProperty('DB_CHECKED') === mark) return (DB_MEMO_ = openDb_(id));
  DB_MEMO_ = ensureDatabase_();
  p.setProperty('DB_CHECKED', DB_MEMO_.getId() + '|' + APP.VERSION);
  return DB_MEMO_;
}
// A known database that will not open is a Google hiccup: try again, then say so. Never start a blank one over it.
function openDb_(id) {
  try { return SpreadsheetApp.openById(id); } catch (e) { Utilities.sleep(1200); }
  try { return SpreadsheetApp.openById(id); } catch (e) { throw new Error('Google Sheets is not answering right now. Nothing was lost. Try again in a minute.'); }
}

function sheet_(name) {
  if (SHEET_MEMO_[name]) return SHEET_MEMO_[name];
  let sh = getDb_().getSheetByName(name);
  if (!sh && SCHEMA[name]) sh = ensureSheet_(getDb_(), name, SCHEMA[name]);
  if (!sh) throw new Error('Missing database sheet: ' + name);
  return (SHEET_MEMO_[name] = sh);
}

function getRows_(name) {
  const sh      = sheet_(name);
  const headers = SCHEMA[name];
  const last = sh.getLastRow();
  if (last < 2) return [];
  const values = sh.getRange(2,1,last-1,headers.length).getValues();
  return values.map((row,idx) => {
    const o = { _row:idx+2 };
    headers.forEach((h,i) => o[h] = DATE_ONLY_[h] ? dateCell_(row[i]) : normalizeCellValue_(row[i]));
    return o;
  }).filter(o => Object.keys(o).some(k => k !== '_row' && o[k] !== ''));
}

// Sheets turns '2026-12-20' into a date cell; read it back as a plain date, not a timestamp.
var DATE_ONLY_ = { dueDate:1, reminderDate:1, expiresOn:1, followUpDate:1, snoozeUntil:1, date:1 };
function dateCell_(v) {
  return v instanceof Date ? Utilities.formatDate(v, Session.getScriptTimeZone(), 'yyyy-MM-dd') : normalizeCellValue_(v);
}

function normalizeCellValue_(v) {
  if (v instanceof Date) return Utilities.formatDate(v, Session.getScriptTimeZone(), "yyyy-MM-dd'T'HH:mm:ss");
  return v === null || typeof v === 'undefined' ? '' : String(v);
}

function getById_(name, id) { return getRows_(name).find(r => r.id === id) || null; }

function appendRow_(name, record) {
  const sh      = sheet_(name);
  const headers = SCHEMA[name];
  sh.appendRow(headers.map(h => toCell_(record[h])));
  return record;
}

function updateRow_(name, id, patch) {
  const sh       = sheet_(name);
  const headers  = SCHEMA[name];
  const rows     = getRows_(name);
  const keyField = name === 'Settings' ? 'key' : 'id';
  const row      = rows.find(r => r[keyField] === id);
  if (!row) throw new Error(name + ' record not found: ' + id);
  headers.forEach((h,i) => {
    if (Object.prototype.hasOwnProperty.call(patch,h)) {
      sh.getRange(row._row,i+1).setValue(toCell_(patch[h]));
      row[h] = normalizeCellValue_(patch[h]);
    }
  });
  delete row._row;
  return row;
}

function deleteRowById_(name, id) {
  const row = getRows_(name).find(r => r.id === id);
  if (row) sheet_(name).deleteRow(row._row);
}

function deleteRowsWhere_(name, predicate) {
  const rows = getRows_(name).filter(predicate).sort((a,b) => b._row - a._row);
  const sh   = sheet_(name);
  rows.forEach(r => sh.deleteRow(r._row));
}

function toCell_(v) {
  if (v === null || typeof v === 'undefined') return '';
  if (typeof v === 'object') return safeJsonCell_(v);
  return /^[=+]/.test(String(v)) ? "'" + v : String(v); // keep text as text, never a formula
}

// ---------- DRIVE ----------
function ensureRootFolder_() {
  const p = PropertiesService.getScriptProperties();
  let id = p.getProperty('ROOT_FOLDER_ID');
  let folder;
  if (id) { try { folder = DriveApp.getFolderById(id); } catch(e) { folder = null; } }
  if (!folder) { folder = DriveApp.createFolder(APP.ROOT_FOLDER_NAME); p.setProperty('ROOT_FOLDER_ID', folder.getId()); }
  return folder;
}

function getRootFolder_() { return ensureRootFolder_(); }

function ensureMatterFolder_(matterId, title) {
  const root = getRootFolder_();
  const name = matterId + ' — ' + sanitizeFileName_(title).slice(0,100);
  return root.createFolder(name);
}

function getMatterFolder_(matter) {
  if (matter && matter.folderId) { try { return DriveApp.getFolderById(matter.folderId); } catch(e) {} }
  const folder = ensureMatterFolder_(matter.id, matter.title);
  updateRow_('Matters', matter.id, { folderId:folder.getId(), updatedAt:isoNow_() });
  return folder;
}

// ---------- SETTINGS TABLE ----------
function getSetting_(key) {
  const row = getRows_('Settings').find(r => r.key === key);
  return row ? row.value : '';
}

function setSetting_(key, value) {
  const now = isoNow_();
  const row = getRows_('Settings').find(r => r.key === key);
  if (row) updateRow_('Settings', row.key, { value, updatedAt:now });
  else appendRow_('Settings', { key, value, updatedAt:now });
}

// ---------- ACTIVITY ----------
function logActivity_(matterId, action, entityType, entityId, details) {
  try {
    appendRow_('ActivityLog', {
      id:makeId_('LOG'), matterId:matterId||'', action:action||'',
      entityType:entityType||'', entityId:entityId||'', details:details||'', createdAt:isoNow_()
    });
  } catch(e) {}
}

// ---------- HELPERS ----------
function makeId_(prefix) { return prefix + '-' + Utilities.getUuid().replace(/-/g,'').slice(0,12).toUpperCase(); }
function isoNow_() { return Utilities.formatDate(new Date(), Session.getScriptTimeZone(), "yyyy-MM-dd'T'HH:mm:ss"); }
function today_() { return Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd'); }
function startOfDay_(d) { return new Date(d.getFullYear(), d.getMonth(), d.getDate()); }
function formatFriendlyDate_(s) { try { return Utilities.formatDate(new Date(s+'T12:00:00'), Session.getScriptTimeZone(), 'MMMM d, yyyy'); } catch(e) { return s; } }
function clean_(v) { return String(v === null || typeof v === 'undefined' ? '' : v).trim(); }
function cleanDate_(v) { const s=clean_(v); if(!s)return ''; const m=s.match(/^\d{4}-\d{2}-\d{2}/); return m?m[0]:s; }
function normalizeDetectedDate_(v) { return clean_(v).slice(0,40); }
function normalize_(v) { return clean_(v).toLowerCase().replace(/\s+/g,' '); }
function safeCell_(v, max) { return String(v||'').slice(0,max||APP.MAX_AI_JSON_CHARS); }
function safeJsonCell_(obj) { return JSON.stringify(obj).slice(0,APP.MAX_AI_JSON_CHARS); }
function sanitizeFileName_(s) { return String(s||'Matter').replace(/[\\/:*?"<>|#%{}~]/g,' ').replace(/\s+/g,' ').trim(); }
function stripExtension_(s) { return String(s||'').replace(/\.[^.]+$/,''); }
function deriveNameFromUrl_(url) { try { const tail=decodeURIComponent(String(url).split('?')[0].split('/').filter(Boolean).pop()||'Linked Document'); return tail.slice(0,120)||'Linked Document'; } catch(e) { return 'Linked Document'; } }
function isGoogleDriveUrl_(url) { return /drive\.google\.com|docs\.google\.com/i.test(url); }
function isOneDriveUrl_(url) { return /1drv\.ms|onedrive\.live\.com|sharepoint\.com/i.test(url); }
function extractGoogleFileId_(url) {
  const patterns = [/\/d\/([a-zA-Z0-9_-]{15,})/, /[?&]id=([a-zA-Z0-9_-]{15,})/, /\/folders\/([a-zA-Z0-9_-]{15,})/];
  for (let i=0;i<patterns.length;i++) { const m=String(url).match(patterns[i]); if(m)return m[1]; }
  return '';
}
function escapeHtml_(s) { return String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#039;'); }