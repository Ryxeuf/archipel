const DAY_HOURS=24;

function members(ship=W.ship) {
  return ship.sailors || [];
}

function active(role,ship=W.ship) {
  return members(ship).filter(m=>m.role===role && !m.debt);
}

function bestSkill(role,ship=W.ship) {
  return Math.max(0,...active(role,ship).map(m=>m.skills[role]));
}

function navBonus(ship=W.ship) {
  return bestSkill('navigation',ship)*.0025;
}

function navigationSpeed(ship=W.ship) {
  return CONFIG.shipSpeed*(1+.2*level('sails',ship))*(1+navBonus(ship))*
    (ship.inv.food>0?1:.5)*(.55+.45*ship.hp/100);
}

function consumeShipProvisions(ship=W.ship,report=msg) {
  ship.foodHours=(ship.foodHours||0)+1+ship.crew;
  const consumed=Math.floor(ship.foodHours/CONFIG.foodPersonHours);
  ship.foodHours%=CONFIG.foodPersonHours;
  const before=ship.inv.food;
  ship.inv.food=Math.max(0,before-consumed);
  if(before>0&&ship.inv.food===0)report('Les vivres sont épuisés : navigation ralentie.');
  return before-ship.inv.food;
}

function crewTick(ship=W.ship,{atSea=!docked()&&!scene,traveling=!!ship.target&&!scene,report=msg}={}) {
  const events={wagesPaid:0,wagesDue:0,fishCaught:0,woodUsed:0,repairAmount:0};
  const woodCost=repairCost(ship);
  for(const sailor of members(ship)) {
    sailor.wageHours++;
    if(sailor.wageHours>=DAY_HOURS) {
      sailor.wageHours-=DAY_HOURS;
      sailor.debt+=CONFIG.wagePerDay;
      events.wagesDue+=CONFIG.wagePerDay;
    }
    if(sailor.debt && ship.gold>=sailor.debt) {
      ship.gold-=sailor.debt;
      events.wagesPaid+=sailor.debt;
      sailor.debt=0;
    }
    if(sailor.debt) {
      if(sailor.wageHours===0)report(sailor.name+' suspend son travail : solde impayée.');
      continue;
    }

    if(sailor.role==='fishing' && atSea && canStow('food',1,ship)) {
      sailor.work++;
      const hours=fishHours(sailor);
      if(sailor.work>=hours) {
        sailor.work-=hours;
        ship.inv.food++;
        sailor.contribution.food++;
        events.fishCaught++;
        gain(sailor,'fishing');
        if(ship.inv.food===1)report(sailor.name+' a pêché de quoi ravitailler le navire.');
      }
    }
    if(sailor.role==='repair') {
      if(ship.hp<=CONFIG.repairThreshold && ship.inv.wood>=woodCost) {
        sailor.work++;
        if(sailor.work>=4) {
          sailor.work=0;
          const amount=Math.min(100-ship.hp,10+Math.floor(sailor.skills.repair/10));
          ship.inv.wood-=woodCost;
          ship.hp+=amount;
          sailor.contribution.repair+=amount;
          events.woodUsed+=woodCost;
          events.repairAmount+=amount;
          gain(sailor,'repair');
          report(sailor.name+' répare la coque : +'+amount+' %, '+woodCost+' bois.');
        }
      }
      if(ship.hp>CONFIG.repairThreshold || ship.inv.wood<woodCost)sailor.work=0;
    }
    if(sailor.role==='navigation' && traveling) {
      sailor.contribution.navigationHours=(sailor.contribution.navigationHours||0)+1;
      gain(sailor,'navigation',.2);
    }
    if(sailor.role==='lookout' && traveling)gain(sailor,'lookout',.2);
  }
  return events;
}
