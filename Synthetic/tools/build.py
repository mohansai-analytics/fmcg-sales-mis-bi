"""Run from the project root. Python 3.12, standard library only."""
from pathlib import Path
from datetime import date,timedelta
import random,csv,calendar,collections,math
r=random.Random(2821)
base=Path('02_Datasets')
def put(path,fields,rows):
 with open(path,'w',newline='',encoding='utf8') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(fields.split());w.writerows(rows)
def master(name,h,data):put(base/'Master_Data'/(name+'.csv'),h,data)
def money(p):return f'{p//100}.{p%100:02}'
areas="""Andhra Pradesh|Visakhapatnam,Vijayawada,Guntur,Tirupati
Telangana|Hyderabad,Warangal,Karimnagar,Nizamabad
Karnataka|Bengaluru,Mysuru,Mangaluru,Hubballi
Tamil Nadu|Chennai,Coimbatore,Madurai,Salem
Kerala|Kochi,Thiruvananthapuram,Kozhikode,Thrissur
Maharashtra|Mumbai,Pune,Nagpur,Nashik
Gujarat|Ahmedabad,Surat,Vadodara,Rajkot
Rajasthan|Jaipur,Jodhpur,Udaipur,Kota
Madhya Pradesh|Indore,Bhopal,Gwalior,Jabalpur
Uttar Pradesh|Lucknow,Kanpur,Noida,Varanasi
West Bengal|Kolkata,Howrah,Durgapur,Siliguri
Odisha|Bhubaneswar,Cuttack,Rourkela,Puri
Delhi|New Delhi,Dwarka,Rohini,Shahdara
Chandigarh|Sector 17,Sector 22,Sector 35,Manimajra
Puducherry|Puducherry,Karaikal,Mahe,Yanam"""
geo=[(i*4+j+1,s,c) for i,line in enumerate(areas.splitlines()) for s,a in [line.split('|')] for j,c in enumerate(a.split(','))]
master('territory','geo_id state market',geo)
master('warehouse','warehouse_id hub',[(i+1,x) for i,x in enumerate('Vijayawada Hyderabad Bengaluru Chennai Kochi Pune Ahmedabad Jaipur Indore Lucknow Kolkata Bhubaneswar'.split())])
master('rep','rep_id rep_name',[(i+1,a+' '+b) for i,(a,b) in enumerate((a,b) for a in 'Meera Sai Amrita Kiran Priya Rohan Geeta Vivek'.split() for b in 'Rao Nair Jain Shah Gupta Sen'.split())])
dist=[];out=[];size=[]
for i in range(120):
 g=i//2;w=[1,2,3,4,5,6,7,8,9,10,11,12,10,8,4][g//4]
 dist.append((i+1,geo[g][2]+[' Central Traders',' Market Supply'][i%2],g+1,(w-1)*4+(i%4)+1,w))
 size.append(r.uniform(.75,1.25)*(1.25 if g%4==0 else 1))
 for j in range(12+i%2):
  out.append((len(out)+1,geo[g][2]+' '+r.choice(['Amber','Jaya','River','Orchid','Anand'])+' Mart '+str(i*15+j+1),i+1,['General','Modern','Institutional'][0 if j<9 else 1 if j<12 else 2]))
master('distributor','dist_id distributor geo_id rep_id warehouse_id',dist)
master('outlet','outlet_id outlet dist_id channel',out)
prod=[]
for i,line in enumerate(['Mango 250ml|Lime 300ml|Apple 1L|Cola 750ml|Orange 200ml|Tea 500ml','Chips 50g|Mixture 200g|Peanuts 100g|Bhujia 150g|Puffs 40g|Murukku 200g','Milk bar 40g|Dark bar 80g|Wafer 25g|Truffle 100g|Almond 60g|Cocoa bites 50g','Pasta 500g|Oats 1kg|Noodles 280g|Poha 500g|Vermicelli 400g|Cereal 300g']):
 for p in line.split('|'):
  k=len(prod);price=[23,18,92,37,17,44,16,56,32,41,13,64,35,89,16,120,62,48,77,152,59,38,48,128][k]
  prod.append((k+1,p,['Beverages','Snacks','Chocolate','Packaged food'][i],price,round(price*r.uniform(.61,.81),2)))
master('product','sku product category list_inr cost_inr',prod)
start=date(2024,1,1)
master('dates','day_id month_start quarter_no week_monday',[(d,d.replace(day=1),(d.month-1)//3+1,d-timedelta(d.weekday())) for d in (start+timedelta(i) for i in range(-7,740))])
targets=[];rows=[];no=0
for m in range(24):
 y=2024+m//12;t=m%12+1;season=[.91,.89,1,1.06,1.16,1.05,.95,.99,1.04,1.19,1.11,1.13][t-1]
 for j,s in enumerate(size):targets.append((date(y,t,1),j+1,j//2+1,round(58500*s*season*(1+.08*(y-2024)),-2)))
 if m==0:
  counts=[round(80000*v*(1+.09*(a//12))/(sum([.91,.89,1,1.06,1.16,1.05,.95,.99,1.04,1.19,1.11,1.13])*2.09)) for a,v in enumerate([.91,.89,1,1.06,1.16,1.05,.95,.99,1.04,1.19,1.11,1.13]*2)]
 n=counts[m] if m<23 else 80000-len(rows)
 while n:
  no+=1;dt=date(y,t,r.randint(1,calendar.monthrange(y,t)[1]));j=r.choices(range(120),weights=size)[0];di,_,g,rep,w=dist[j]
  oid,_,_,ch=out[25*(j//2)+12*(j%2)+r.randrange(12+j%2)]
  order=dt-timedelta(r.randrange(3));delay=r.choices([0,1,2,3,4],[25,47,16,8,4 if w!=10 else 18])[0]
  k=min(n,r.choices([1,2,3,4,5],[14,32,30,17,7])[0]);n-=k
  chosen=set()
  while len(chosen)<k:
   seg=r.choices(range(4),[44 if t in (4,5,6) else 22,32,31 if t in (10,11,12) else 17,24])[0];chosen.add(seg*6+r.randrange(6))
  for l,p in enumerate(sorted(chosen),1):
   sku,name,cat,price,cost=prod[p];qty=r.randint(2,9)*6*{'General':1,'Modern':2,'Institutional':3}[ch];requested=qty+(6 if r.random()<.047 else 0)
   bp=r.choice([0,100,250,300,500])+(300 if ch!='General' else 0)
   unit=round(price*(100+4*(y-2024)));uc=round(cost*(100+3*(y-2024)));gross=qty*unit;disc=(gross*bp+5000)//10000
   rows.append([f'INV{no:06}',l,f'ORD{no:06}',str(order),str(dt),str(dt+timedelta(delay)),g,di,oid,rep,w,sku,requested,qty,money(unit),money(uc),bp,geo[g-1][1],name])
master('targets','month_start dist_id geo_id target_inr',targets)
h='invoice line_no order_id order_date invoice_date dispatch_date geo_id dist_id outlet_id rep_id warehouse_id sku requested packs price unit_cost discount_bp state product'
files=collections.defaultdict(list)
for i,row in enumerate(rows):
 a=row.copy();month=a[4][:7]
 if i%113==0:a[-1]=' '+a[-1].upper()+' '
 if i%241==0:a[-2]=''
 if i%379==0:a[4]='/'.join(a[4].split('-')[::-1])
 files[month].append(a)
 if i%401==0:files[month].append(a)
for m,a in files.items():put(base/'Raw'/f'{m}.csv',h,a)
import clean
