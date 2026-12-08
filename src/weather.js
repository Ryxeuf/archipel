const SEA_WEATHER_HOURS = 12;
const SEA_WEATHER = {
  fair: {id:'fair', label:'Mer maniable', speedFactor:1},
  following: {id:'following', label:'Vent portant', speedFactor:1.12},
  calm: {id:'calm', label:'Calme plat', speedFactor:0.87},
  squall: {id:'squall', label:'Grains', speedFactor:0.72}
};

function seaWeather(seed=W.seed, hour=W.time) {
  const period = Math.floor(Math.max(0, hour) / SEA_WEATHER_HOURS);
  if (period < 2) return {...SEA_WEATHER.fair, nextChange:2*SEA_WEATHER_HOURS};

  const roll = rng(seed + '|sea-weather|' + period)();
  const conditions = roll < .33 ? SEA_WEATHER.fair : roll < .59 ? SEA_WEATHER.following
    : roll < .82 ? SEA_WEATHER.calm : SEA_WEATHER.squall;
  return {...conditions, nextChange:(period+1)*SEA_WEATHER_HOURS};
}
