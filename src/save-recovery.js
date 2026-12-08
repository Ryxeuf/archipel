let localRecoveryNotice = '';
let recoveredSaveRaw = null;
let localGameWritable = true;

function localRecoveryMessage() {
  return localRecoveryNotice;
}

function localRecoveryRaw() {
  return recoveredSaveRaw;
}

function canWriteLocalGame() {
  return localGameWritable;
}

function readLocalSave(key) {
  try {
    return {raw: localStorage.getItem(key), unavailable: false};
  } catch {
    return {raw: null, unavailable: true};
  }
}

function loadLocalSave(raw) {
  if (raw === null) return false;
  try {
    loadWorld(raw);
    return true;
  } catch {
    return false;
  }
}

function archiveLocalSave(key, existing, raw) {
  if (existing.unavailable) return false;
  if (existing.raw !== null) return existing.raw === raw;

  try {
    localStorage.setItem(key, raw);
    return localStorage.getItem(key) === raw;
  } catch {
    return false;
  }
}

function restoreLocalGame() {
  const current = readLocalSave(KEY);
  const backupKey = KEY + '-recovery';
  const archive = readLocalSave(backupKey);
  recoveredSaveRaw = archive.raw;
  localRecoveryNotice = '';
  localGameWritable = true;

  if (loadLocalSave(current.raw)) {
    if (archive.raw !== null) localRecoveryNotice = 'Une copie de secours d’une ancienne sauvegarde est disponible à l’export.';
    return KEY;
  }

  if (current.raw !== null) {
    recoveredSaveRaw = current.raw;
    const archived = archiveLocalSave(backupKey, archive, current.raw);
    if (!archived) localGameWritable = false;
    localRecoveryNotice = archived
      ? 'La sauvegarde locale est illisible. Son contenu brut a été conservé dans une copie de secours.'
      : 'La sauvegarde locale illisible reste à son emplacement. Son contenu brut est disponible à l’export.';
  } else if (current.unavailable) {
    localGameWritable = false;
    localRecoveryNotice = 'La sauvegarde locale n’a pas pu être lue. Son emplacement reste protégé.';
  }

  if (!localGameWritable) storageOK = false;

  let restoredKey = null;
  let skipped = false;
  let rejectedLegacy = null;
  for (const key of LEGACY_KEYS) {
    const candidate = readLocalSave(key);
    if (loadLocalSave(candidate.raw)) {
      restoredKey = key;
      break;
    }
    if (candidate.unavailable || candidate.raw !== null) skipped = true;
    if (rejectedLegacy === null && candidate.raw !== null) rejectedLegacy = candidate.raw;
  }

  if (current.raw === null && archive.raw === null && rejectedLegacy !== null) {
    recoveredSaveRaw = rejectedLegacy;
    if (!current.unavailable) archiveLocalSave(backupKey, archive, rejectedLegacy);
    localRecoveryNotice += (localRecoveryNotice ? ' ' : '') + 'Une sauvegarde antérieure illisible est disponible à l’export.';
  }

  const messages = [localRecoveryNotice];
  if (restoredKey && (localRecoveryNotice || skipped)) messages.push('La dernière partie valide a été chargée.');
  else if (localRecoveryNotice || skipped) messages.push('Aucune sauvegarde valide n’a été trouvée. Une nouvelle partie a été ouverte.');
  if (!localRecoveryNotice && archive.raw !== null) messages.push('Une copie de secours est disponible à l’export.');
  if (!localGameWritable) messages.push('Pour cette session, les progrès restent en mémoire et peuvent être exportés.');
  localRecoveryNotice = messages.filter(Boolean).join(' ');

  if (restoredKey) {
    if (localGameWritable) save(false);
  } else {
    init('premiers-vents');
  }
  return restoredKey;
}
