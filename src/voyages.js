function voyagePortKnown(id) {
  return typeof id==='string' && island(id)?.port &&
    (id==='p0' || W.seen[id] || missionMapDestinations().some(port=>port.id===id));
}

function normalizeVoyage() {
  const saved = W.voyage;
  const stops = Array.isArray(saved?.stops)
    ? saved.stops.filter(voyagePortKnown)
    : [];
  const lastPortId = typeof saved?.lastPortId === 'string' && island(saved.lastPortId)?.port
    ? saved.lastPortId
    : null;
  const target = W.ship.target;
  let status = saved?.status;
  if (!stops.length) status = lastPortId ? 'completed' : 'draft';
  else if (!['draft', 'underway', 'paused', 'at_stop'].includes(status)) status = 'draft';
  if (status === 'underway') {
    const port = island(stops[0]);
    if (target?.route !== true || target.portId !== port.id || dist(port, target) > .001) {
      status = 'paused';
    }
  }
  if (status !== 'underway' && target?.route) W.ship.target = null;
  const interruptedBy = status === 'paused' && typeof saved?.interruptedBy === 'string'
    ? saved.interruptedBy
    : null;
  const arrivals = Array.isArray(saved?.arrivals)
    ? saved.arrivals.filter(event=>Number.isFinite(event?.time)&&island(event.portId)?.port)
    : [];
  W.voyage = {stops, status, lastPortId, interruptedBy, arrivals};
}

function voyageStops() {
  return W.voyage.stops.map(island).filter(Boolean);
}

function saveVoyageEdit() {
  render();
  save(false);
  return true;
}

function voyageAddStop(id, {next = false} = {}) {
  const voyage = W.voyage;
  if (voyage.status === 'underway' || !voyagePortKnown(id) || !shipCapability(NAV_CAPS.plan).allowed) return false;
  if (voyage.status === 'completed') {
    voyage.status = 'draft';
    voyage.lastPortId = null;
    voyage.arrivals = [];
  }
  if (next) voyage.stops.unshift(id);
  else voyage.stops.push(id);
  return saveVoyageEdit();
}

function voyageRemoveStop(index) {
  const voyage = W.voyage;
  if (voyage.status === 'underway' || !Number.isInteger(index) || !voyage.stops[index] ||
      !shipCapability(NAV_CAPS.plan).allowed) return false;
  voyage.stops.splice(index, 1);
  if (!voyage.stops.length) {
    voyage.status = voyage.lastPortId ? 'completed' : 'draft';
    voyage.interruptedBy = null;
  }
  return saveVoyageEdit();
}

function voyageMoveStop(index, delta) {
  const voyage = W.voyage;
  const to = index + delta;
  if (voyage.status === 'underway' || !Number.isInteger(index) || !Number.isInteger(delta) ||
      !delta || !voyage.stops[index] || !voyage.stops[to] || !shipCapability(NAV_CAPS.plan).allowed) return false;
  const [id] = voyage.stops.splice(index, 1);
  voyage.stops.splice(to, 0, id);
  return saveVoyageEdit();
}

function voyageStart() {
  const voyage = W.voyage;
  const port = island(voyage.stops[0]);
  if (voyage.status === 'underway' || !port) return false;
  const {status, interruptedBy} = voyage;
  voyage.status = 'underway';
  voyage.interruptedBy = null;
  if (!setCourse(port, {route: true})) {
    Object.assign(voyage, {status, interruptedBy});
    return false;
  }
  if (!W.ship.target && voyageCourseArrived({route: true, portId: port.id})) {
    return saveVoyageEdit();
  }
  return true;
}

function voyageInterrupt(reason = 'paused') {
  const voyage = W.voyage;
  if (voyage.status !== 'underway' && voyage.status !== 'at_stop') return false;
  if (W.ship.target?.route) W.ship.target = null;
  voyage.status = 'paused';
  voyage.interruptedBy = reason;
  return true;
}

function voyageCourseArrived(target) {
  const voyage = W.voyage;
  if (target?.route !== true || voyage.status !== 'underway' || target.portId !== voyage.stops[0]) {
    return false;
  }
  voyage.lastPortId = voyage.stops.shift();
  voyage.arrivals.push({portId:voyage.lastPortId,time:W.time});
  voyage.status = voyage.stops.length ? 'at_stop' : 'completed';
  return true;
}

function withdrawMissionCourse(id) {
  const voyage=W.voyage;
  if(!voyage||voyagePortKnown(id))return;
  if(W.ship.target?.portId===id) {
    if(W.ship.target.route)voyageInterrupt('destination_unavailable');
    W.ship.target=null;
  }
  voyage.stops=voyage.stops.filter(portId=>portId!==id);
  if(!voyage.stops.length && voyage.status!=='completed') {
    voyage.status=voyage.lastPortId?'completed':'draft';
    voyage.interruptedBy=null;
  }
}

function previewVoyage(stops = voyageStops()) {
  const speed = navigationSpeed();
  let origin = W.ship;
  let distance = 0;
  const legs = stops.map(stop => {
    const length = dist(origin, stop);
    origin = stop;
    distance += length;
    return {id: stop.id, name: stop.name, distance: length, seconds: length / speed};
  });
  return {distance, legs, seconds: distance / speed};
}

var forecastVoyage = (() => {
  const quietVoyageReport = () => {};

  function forecastVoyageHour(ship, captain, traveling) {
    const foodUsed = consumeShipProvisions(ship, quietVoyageReport);
    const {fishCaught, wagesPaid, wagesDue, woodUsed, repairAmount} = crewTick(ship, {
      captain, atSea: traveling, traveling, aboard: true, report: quietVoyageReport
    });
    return {foodUsed, fishCaught, wages: wagesPaid, wagesDue, woodUsed, repairAmount};
  }

  function forecastVoyageProvisions() {
    const ship = structuredClone(W.ship);
    const captain = structuredClone(W.captain);
    const day = DAY_HOURS;
    const horizon = 365 * day;
    const people = 1 + ship.crew;
    let dailyFishing = 0;
    let autonomyHours = ship.inv.food > 0 ? null : 0;
    let hours = 0;
    while (hours < day || (autonomyHours === null && hours < horizon)) {
      // Once nobody can fish, the remaining supply depends only on the ration clock.
      if (![captain, ...members(ship)].some(actor => actor.role === 'fishing' && actor.debt <= ship.gold &&
          workDecision('fishing', {...actor, debt: 0}).allowed)) {
        const personHours = ship.inv.food * CONFIG.foodPersonHours - (ship.foodHours || 0);
        const emptyAt = hours + Math.ceil(personHours / people);
        if (autonomyHours === null && emptyAt <= horizon) autonomyHours = emptyAt;
        break;
      }
      const {fishCaught} = forecastVoyageHour(ship, captain, true);
      hours++;
      if (hours <= day) dailyFishing += fishCaught;
      if (ship.inv.food === 0 && autonomyHours === null) autonomyHours = hours;
    }
    return {autonomyHours, dailyConsumption: people * day / CONFIG.foodPersonHours, dailyFishing};
  }

  function simulateVoyage(stops) {
    const ship = structuredClone(W.ship);
    const captain = structuredClone(W.captain);
    const tickSeconds = CONFIG.tickMs / 1000;
    let untilTick = tickSeconds;
    let time = W.time;
    let origin = W.ship;
    const result = {
      distance: 0, legs: [], seconds: 0, foodUsed: 0, fishCaught: 0, wages: 0, wagesDue: 0, woodUsed: 0, repairAmount: 0,
      foodExhausted: ship.inv.food === 0, weather: []
    };
    for (const stop of stops) {
      const leg = {
        id: stop.id, name: stop.name, distance: dist(origin, stop),
        seconds: 0, foodUsed: 0, fishCaught: 0, wages: 0, wagesDue: 0, woodUsed: 0, repairAmount: 0
      };
      let remaining = leg.distance;
      while (remaining > 0) {
        const conditions = seaWeather(W.seed, time);
        if (result.weather.at(-1)?.id !== conditions.id) result.weather.push(conditions);
        const passage = advancePassage(ship, captain, remaining, untilTick, conditions);
        remaining -= passage.distance;
        leg.seconds += passage.seconds;
        const arrived = remaining === 0;
        if (arrived && passage.seconds < untilTick - 1e-9) {
          untilTick -= passage.seconds;
          break;
        }

        // An arrival on a tick feeds the crew at the quay, where they cannot fish.
        untilTick = tickSeconds;
        time++;
        const hour = forecastVoyageHour(ship, captain, !arrived);
        leg.foodUsed += hour.foodUsed;
        leg.fishCaught += hour.fishCaught;
        leg.wages += hour.wages;
        leg.wagesDue += hour.wagesDue;
        leg.woodUsed += hour.woodUsed;
        leg.repairAmount += hour.repairAmount;
        if (ship.inv.food === 0) result.foodExhausted = true;
      }
      result.legs.push(leg);
      result.distance += leg.distance;
      result.seconds += leg.seconds;
      result.foodUsed += leg.foodUsed;
      result.fishCaught += leg.fishCaught;
      result.wages += leg.wages;
      result.wagesDue += leg.wagesDue;
      result.woodUsed += leg.woodUsed;
      result.repairAmount += leg.repairAmount;
      origin = stop;
    }
    result.endingFood = ship.inv.food;
    result.unpaidWages = ship.sailors.reduce((total, sailor) => total + sailor.debt, 0);
    return {...result, ...forecastVoyageProvisions()};
  }

  return function forecastVoyage(stops = voyageStops()) {
    if (!shipCapability(NAV_CAPS.forecast).allowed) return null;
    return simulateVoyage(stops);
  };
})();
