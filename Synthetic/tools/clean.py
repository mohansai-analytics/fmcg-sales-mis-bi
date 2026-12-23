import csv,collections,datetime as dt
from pathlib import Path
from decimal import Decimal as D,ROUND_HALF_UP
b=Path('02_Datasets')
def read(p):
 with open(p) as f: yield from csv.DictReader(f)
def master(n):return list(read(b/'Master_Data'/f'{n}.csv'))
def index(n):return {next(iter(a.values())):a for a in master(n)}
p=index('product');g=index('territory');o=index('outlet');d=index('distributor');dates=index('dates');wh=index('warehouse');rep=index('rep')
target={(a['month_start'],a['dist_id']):D(a['target_inr']) for a in master('targets') if d[a['dist_id']]['geo_id']==a['geo_id']}
assert len(target)==2880 and min(target.values())>0
seen={};headers={};logs=[];facts=[];raw=0
for path in sorted((b/'Raw').glob('*.csv')):
 for i,a in enumerate(read(path),2):
  raw+=1;k=a['invoice'],a['line_no']
  def log(col,v):logs.append([path.name,i,*k,col,a.get(col,''),v])
  if k in seen:
   assert seen[k]==a;log('duplicate','remove');continue
  seen[k]=a.copy()
  for col,v in [('product',p[a['sku']]['product']),('state',g[a['geo_id']]['state']),('invoice_date',dt.datetime.strptime(a['invoice_date'],'%d/%m/%Y').date().isoformat() if '/' in a['invoice_date'] else a['invoice_date'])]:
   if a[col]!=v:log(col,v);a[col]=v
  assert all(a.values()) and a['invoice_date'][:7]==path.stem
  assert all(a[c] in dates for c in ('invoice_date','order_date','dispatch_date')) and a['order_date']<=a['invoice_date']<=a['dispatch_date']
  assert a['dist_id']==o[a['outlet_id']]['dist_id'] and all(a[c]==d[a['dist_id']][c] for c in ['geo_id','rep_id','warehouse_id'])
  assert a['rep_id'] in rep and a['warehouse_id'] in wh
  header=list(a.values())[2:11];assert headers.setdefault(k[0],header)==header
  q=int(a['packs']);bp=int(a['discount_bp']);assert int(a['requested'])>=q>0 and 0<=bp<10000 and min(D(a['price']),D(a['unit_cost']))>0
  gross=q*D(a['price']);disc=(gross*bp/10000).quantize(D('.01'),ROUND_HALF_UP);cost=q*D(a['unit_cost'])
  a.update(gross=gross,discount=disc,net=gross-disc,cogs=cost,profit=gross-disc-cost,late=int((dt.date.fromisoformat(a['dispatch_date'])-dt.date.fromisoformat(a['invoice_date'])).days>2),month_start=a['invoice_date'][:7]+'-01')
  facts.append(a)
assert len(facts)==80000 and len(headers)==len(set(h[0] for h in headers.values()))
assert raw-len(facts)==sum(x[4]=='duplicate' for x in logs)
def write(path,fields,data):
 with open(path,'w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(fields);w.writerows(data)
write(b/'Cleaned/sales.csv',facts[0].keys(),[a.values() for a in facts])
write('07_Documentation/Corrections.csv','source row invoice line field before after'.split(),logs)
summary=[]
for (m,j),t in target.items():
 summary.append([int(m[:4]),m[5:7],g[d[j]['geo_id']]['state'],int(j),t])
groups=collections.defaultdict(list)
for a in facts:groups[a['month_start'],a['dist_id']].append(a)
for v,key in zip(summary,target):
 aa=groups[key];inv=set(a['invoice'] for a in aa)
 v.extend([sum(D(a[c]) for a in aa) for c in ('net','profit','packs','requested','gross','discount','cogs')]+[len(inv),len(set(a['invoice'] for a in aa if a['late'])),len(aa)])
write(b/'Cleaned/monthly.csv','Year Month State Distributor Target Net Profit Packs Requested Gross Discount Cost Orders Delayed Lines'.split(),summary)
print(raw,len(headers),collections.Counter(a[4] for a in logs),[sum(row[i] for row in summary) for i in range(4,15)])
