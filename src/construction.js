const SHIP_PARTS = {planks: 'Planches', fasteners: 'Ferrures'};

const CRAFT_RECIPES = {
  planks: {label: SHIP_PARTS.planks, good: 'wood', quantity: 2},
  fasteners: {label: SHIP_PARTS.fasteners, good: 'iron', quantity: 2}
};

const SHIP_HULLS = {
  standard: {label: 'Coque de L’Éclaireur', cargo: 0, speedFactor: 1},
  cargo: {label: 'Coque de transport', cargo: 15, speedFactor: .92, parts: {planks: 4, fasteners: 2}, gold: 45, hours: 8},
  cutter: {label: 'Coque fine', cargo: -5, speedFactor: 1.12, parts: {planks: 3, fasteners: 3}, gold: 65, hours: 12}
};

function hullModel(ship = W.ship, hullId = ship?.construction?.hull) {
  return Object.hasOwn(SHIP_HULLS, hullId) ? SHIP_HULLS[hullId] : SHIP_HULLS.standard;
}

function normalizeConstruction() {
  const ship = W.ship;
  for (const part of Object.keys(SHIP_PARTS)) {
    const quantity = ship.inv[part];
    if (!Number.isSafeInteger(quantity) || quantity < 0) ship.inv[part] = 0;
  }

  const saved = ship.construction;
  const savedOwned = Array.isArray(saved?.owned) ? saved.owned : [];
  const owned = [...new Set(['standard', ...savedOwned.filter(id => typeof id === 'string' && Object.hasOwn(SHIP_HULLS, id))])];
  const hull = owned.includes(saved?.hull) ? saved.hull : 'standard';
  const pending = saved?.order;
  let order = null;
  if (pending && typeof pending.hullId === 'string' && Object.hasOwn(SHIP_HULLS, pending.hullId) &&
      !owned.includes(pending.hullId) && typeof pending.portId === 'string' && island(pending.portId)?.port &&
      Number.isSafeInteger(pending.hours) && pending.hours >= 0 && pending.hours < SHIP_HULLS[pending.hullId].hours &&
      Number.isSafeInteger(pending.lastWorkedAt) && pending.lastWorkedAt >= 0 && pending.lastWorkedAt <= W.time) {
    const {hullId, portId, hours, lastWorkedAt} = pending;
    order = {hullId, portId, hours, lastWorkedAt};
  }
  ship.construction = {hull, owned, order};
}

function constructionResult(message = '') {
  return {allowed: !message, message};
}

function saveConstructionAction(message) {
  msg(message);
  save(false);
  render();
  return true;
}

function workshopDecision(id) {
  if (!Object.hasOwn(CRAFT_RECIPES, id)) return constructionResult('Cette recette est inconnue.');
  if (W.combat?.stage === 'engaged') return constructionResult('L’atelier est suspendu pendant le combat.');
  if (!atCraftWorkshop()) return constructionResult('Rejoignez le poste de l’atelier à bord.');
  return constructionResult();
}

function craftDecision(id) {
  const access = workshopDecision(id);
  if (!access.allowed) return access;
  const {good, quantity} = CRAFT_RECIPES[id];
  if (W.ship.inv[good] < quantity) {
    return constructionResult('Il faut ' + quantity + ' unités de ' + NAMES[good].toLowerCase() + ' en cale.');
  }
  return constructionResult();
}

function craftPart(id) {
  if (!craftDecision(id).allowed) return false;
  const {label, good, quantity} = CRAFT_RECIPES[id];
  W.ship.inv[good] -= quantity;
  W.ship.inv[id]++;
  return saveConstructionAction(label + ' · 1 pièce fabriquée.');
}

function recyclePartDecision(id) {
  const access = workshopDecision(id);
  if (!access.allowed) return access;
  if (W.ship.inv[id] < 1) return constructionResult('Aucune pièce à recycler.');
  return constructionResult();
}

function recyclePart(id) {
  if (!recyclePartDecision(id).allowed) return false;
  const {good} = CRAFT_RECIPES[id];
  W.ship.inv[id]--;
  W.ship.inv[good]++;
  return saveConstructionAction('Pièce recyclée · 1 unité de ' + NAMES[good].toLowerCase() + ' récupérée.');
}

function constructionDecision(id) {
  const model = Object.hasOwn(SHIP_HULLS, id) ? SHIP_HULLS[id] : null;
  if (!model?.parts) return constructionResult('Ce modèle ne se commande pas au chantier.');
  if (!servicePort()) return constructionResult('Mettez-vous à quai pour passer commande.');

  const ship = W.ship;
  if (ship.construction.owned.includes(id)) return constructionResult('Vous possédez déjà cette coque.');
  if (ship.construction.order) return constructionResult('Une coque est déjà en construction.');
  for (const [part, quantity] of Object.entries(model.parts)) {
    if (ship.inv[part] < quantity) return constructionResult('Il faut ' + quantity + ' ' + SHIP_PARTS[part].toLowerCase() + ' en cale.');
  }
  if (ship.gold < model.gold) return constructionResult('Il faut ' + model.gold + ' PO pour passer commande.');
  return constructionResult();
}

function startConstruction(id) {
  if (!constructionDecision(id).allowed) return false;
  const port = servicePort();
  const ship = W.ship, model = SHIP_HULLS[id];
  for (const [part, quantity] of Object.entries(model.parts)) ship.inv[part] -= quantity;
  ship.gold -= model.gold;
  ship.construction.order = {hullId: id, portId: port.id, hours: 0, lastWorkedAt: W.time};
  return saveConstructionAction(model.label + ' commandée au chantier de ' + port.name + '.');
}

function constructionTick() {
  const {construction} = W.ship;
  const order = construction.order;
  if (!order || order.lastWorkedAt >= W.time || servicePort()?.id !== order.portId) return false;

  order.hours++;
  order.lastWorkedAt = W.time;
  const model = SHIP_HULLS[order.hullId];
  if (order.hours >= model.hours) {
    construction.owned.push(order.hullId);
    construction.order = null;
    msg(model.label + ' terminée et disponible pour installation au port.');
  }
  save(false);
  return true;
}

function installHullDecision(id) {
  if (!Object.hasOwn(SHIP_HULLS, id)) return constructionResult('Ce modèle de coque est inconnu.');
  if (!servicePort()) return constructionResult('Mettez-vous à quai pour changer de coque.');

  const ship = W.ship;
  if (!ship.construction.owned.includes(id)) return constructionResult('Vous ne possédez pas cette coque.');
  if (ship.construction.hull === id) return constructionResult('Cette coque est déjà installée.');
  if (holdUsed(ship.inv, ship.fittings.slots) > capacity(ship, id)) {
    return constructionResult('Allégez la cale avant d’installer cette coque.');
  }
  return constructionResult();
}

function installHull(id) {
  if (!installHullDecision(id).allowed) return false;
  W.ship.construction.hull = id;
  return saveConstructionAction(SHIP_HULLS[id].label + ' installée.');
}

function constructionRefundInventory(ship, model) {
  const inventory = {...ship.inv};
  for (const [part, quantity] of Object.entries(model.parts)) inventory[part] += quantity;
  return inventory;
}

function cancelConstructionDecision() {
  const ship = W.ship, order = ship.construction.order;
  if (!order) return constructionResult('Aucune commande de coque en cours.');
  if (servicePort()?.id !== order.portId) return constructionResult('Retournez au port de commande pour annuler le chantier.');

  const restored = constructionRefundInventory(ship, SHIP_HULLS[order.hullId]);
  if (holdUsed(restored, ship.fittings.slots) > capacity(ship)) {
    return constructionResult('Libérez de la place en cale pour récupérer les pièces.');
  }
  return constructionResult();
}

function cancelConstruction() {
  if (!cancelConstructionDecision().allowed) return false;
  const ship = W.ship, model = SHIP_HULLS[ship.construction.order.hullId];
  Object.assign(ship.inv, constructionRefundInventory(ship, model));
  ship.gold += model.gold;
  ship.construction.order = null;
  return saveConstructionAction('Construction annulée. Les pièces et les ' + model.gold + ' PO ont été rendues.');
}
