import json,sys,statistics
for line in open(sys.argv[1]):
 x=json.loads(line)
 s=x["samples"]
 def mean(key):
  mm=[r['metrics'][key+'_ms'] for r in s]
  count=sum(m['count'] for m in mm)
  return sum((m['mean'] or 0)*m['count'] for m in mm)/count if count else 0
 def p95(key):return statistics.median(r['metrics'][key+'_ms']['p95'] for r in s)
 water=sum(r['water_ms'] for r in s)/sum(r['metrics']['draw_map_ms']['count'] for r in s)
 c=s[-1]['context']
 print('|', ' | '.join(map(str,[x['width'],x['mode'],c['cells'],str(c['canvas_width'])+'×'+str(c['canvas_height'])]+[round(y,3) for y in [1000/mean('frame'),p95('frame'),mean('draw_map'),p95('draw_map'),water,mean('apply_snapshot'),mean('positions'),mean('sync')]])),'|')
