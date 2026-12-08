const DAY_HOURS=24;

function members(ship=W.ship) {
  return ship.sailors || [];
}

function active(role,ship=W.ship) {
  return members(ship).filter(m=>m.role===role && !m.debt && m.available!==false);
}

function bestSkill(role,ship=W.ship) {
  return Math.max(0,...active(role,ship).map(m=>m.skills[role]));
}

function navBonus(ship=W.ship) {
  return bestSkill('navigation',ship)*.0025;
}

function navigationSpeed(ship=W.ship,weather=seaWeather()) {
  return CONFIG.shipSpeed*(1+.2*level('sails',ship))*(1+navBonus(ship))*
    (ship.inv.food>0?1:.5)*(.55+.45*ship.hp/100)*weather.speedFactor*hullModel(ship).speedFactor;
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

function crewTick(ship=W.ship,{
  captain=ship===W.ship?W.captain:null, atSea=!docked()&&!scene, traveling=!!ship.target&&!scene,
  aboard=!scene, repairs=true, report=msg
}={}) {
  const events={wagesPaid:0,wagesDue:0,fishCaught:0,woodUsed:0,repairAmount:0};
  const woodCost=repairCost(ship);
  const workers=captain?[...members(ship),captain]:members(ship);
  for(const worker of workers) {
    if(worker!==captain) {
      worker.wageHours++;
      if(worker.wageHours>=DAY_HOURS) {
        worker.wageHours-=DAY_HOURS;
        worker.debt+=CONFIG.wagePerDay;
        events.wagesDue+=CONFIG.wagePerDay;
      }
      if(worker.debt && ship.gold>=worker.debt) {
        ship.gold-=worker.debt;
        events.wagesPaid+=worker.debt;
        worker.debt=0;
      }
      if(worker.debt && worker.wageHours===0)report(worker.name+' suspend son travail : solde impayée.');
    }
    if(!workDecision(worker.role,worker,{aboard}).allowed)continue;

    if(worker.role==='fishing' && atSea && canStow('food',1,ship)) {
      worker.work++;
      const hours=fishHours(worker);
      if(worker.work>=hours) {
        worker.work-=hours;
        ship.inv.food++;
        if(worker.contribution)worker.contribution.food++;
        events.fishCaught++;
        gain(worker,'fishing',PRACTICE_XP.fishing);
        if(ship.inv.food===1)report(worker.name+' a pêché de quoi ravitailler le navire.');
      }
    }
    if(worker.role==='repair' && repairs) {
      if(ship.hp<=CONFIG.repairThreshold && ship.inv.wood>=woodCost) {
        worker.work++;
        if(worker.work>=4) {
          worker.work=0;
          const amount=Math.min(100-ship.hp,10+Math.floor(worker.skills.repair/10));
          ship.inv.wood-=woodCost;
          ship.hp+=amount;
          if(worker.contribution)worker.contribution.repair+=amount;
          events.woodUsed+=woodCost;
          events.repairAmount+=amount;
          gain(worker,'repair',PRACTICE_XP.repair);
          report(worker.name+' répare la coque : +'+amount+' %, '+woodCost+' bois.');
        }
      }
      if(ship.hp>CONFIG.repairThreshold || ship.inv.wood<woodCost)worker.work=0;
    }
    if(worker.role==='navigation' && traveling && worker.contribution) {
      worker.contribution.navigationHours=(worker.contribution.navigationHours||0)+1;
    }
  }
  return events;
}
