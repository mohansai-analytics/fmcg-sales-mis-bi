from pathlib import Path
from collections import defaultdict
import csv,datetime
from decimal import Decimal as D
p=Path(__file__).resolve().parents[1]
def csvout(p,rows):
 p.parent.mkdir(parents=True,exist_ok=True)
 with open(p,'w',newline='') as f:csv.writer(f,lineterminator='\n').writerows(rows)
i=0
cs=['MRTSSM4451USN', 'MRTSSM4453USN', 'MRTSSM446USN']
lab=['Grocery', 'Beverage stores', 'Health and care']
cols=list('abcd'[:len(cs)])
units='USD million'
data=defaultdict(dict);raw=[];sr=[];norm=[];missing=dup=bad=0
for j,s in enumerate(cs):
 path=p/'Raw_Data'/(s+'.csv');r=list(csv.reader(path.open()));assert r[0][1]==s
 sr.append([s,lab[j],('ratio' if s=='ISRATIO' else units.split(' except')[0])])
 for x,y in r[1:]:
  raw.append([x,s,y])
  if y.strip() in ['.','']:missing+=1;continue
  d=datetime.date.fromisoformat(x.strip());v=D(y.strip());assert d.day==1 and v.is_finite()
  if s in data[x]:assert data[x][s]==v;dup+=1;continue
  data[x][s]=v;norm.append([d,s,v])
assert all(len(a)==len(cs) for a in data.values())
wide=[];vs=[]
for x,z in sorted(data.items()):
 a,b,c,e=([z[s] for s in cs]+[0,0])[:4];val=[a+b+c,a-b,b/a,a/b,a-b][i]
 wide.append([x,*[z[s] for s in cs],val]);vs.append(val)
a=wide[-1];b=wide[-1-(4 if i==2 else 12)];assert int(a[0][:4])==int(b[0][:4])+1 and a[0][4:]==b[0][4:]
freq='quarterly' if i==2 else 'monthly';period=a[0][:7] if i!=2 else a[0][:4]+' Q'+str(int(a[0][5:7])//3+1)
def fmt(x):return f'{x:.2%}' if i==2 else f'{x:,.2f}'
csvout(p/'Cleaned_Data/observations.csv',[['period','series_id','amount']]+norm)
csvout(p/'Cleaned_Data/series.csv',[['series_id','label','unit']]+sr)
csvout(p/'Cleaned_Data/performance.csv',[['period',*cols,'indicator']]+wide)
print(len(norm),"observations",len(wide),"periods")
