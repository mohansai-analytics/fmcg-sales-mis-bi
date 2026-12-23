import csv, sqlite3, json, pathlib, collections
from decimal import Decimal as D
from pathlib import Path
db=sqlite3.connect(':memory:')
root=Path('02_Datasets')
def load(f):
 with open(f) as h:
  rd=csv.reader(h);head=next(rd);rows=list(rd)
 assert all(len(x)==len(head) for x in rows)
 db.execute(f"create table {f.stem} ("+','.join(c+' '+('TEXT' if c in ['invoice','order_id','month_start','day_id','invoice_date','order_date','dispatch_date','state','product','market','category','rep_name','outlet','distributor','channel','week_monday','hub'] else 'NUMERIC') for c in head)+')')
 db.executemany('insert into '+f.stem+' values ('+','.join(['?']*len(head))+')',rows)
 return head,rows
masters={f.stem:load(f) for f in sorted((root/'Master_Data').glob('*.csv'))}
h,lines=load(root/'Cleaned/sales.csv');mh,m=load(root/'Cleaned/monthly.csv')
for n,(hdr,rows) in masters.items():assert len(set(tuple(a[:2 if n=='targets' else 1]) for a in rows))==len(rows)
q=db.execute
assert not q("select invoice,line_no from sales group by 1,2 having count(*)>1").fetchall()
assert q("select count(*) from sales where abs(gross-discount-net)>.001 or abs(net-cogs-profit)>.001 or abs(price*packs-gross)>.001 or abs(unit_cost*packs-cogs)>.001 or abs(discount-round(gross*discount_bp/10000.0,2))>.001").fetchone()[0]==0
res=q('''with a as (select month_start,dist_id,sum(net) v,sum(profit) p,count(distinct invoice) o,sum(packs) z,count(distinct case when late=1 then invoice end) l from sales group by 1,2)
select count(*) from targets t left join a using(month_start,dist_id) join monthly m on m.Distributor=t.dist_id and m.Year=cast(substr(t.month_start,1,4) as int) and m.Month=cast(substr(t.month_start,6,2) as int)
where abs(coalesce(a.v,0)-m.Net)<.001 and abs(coalesce(a.p,0)-m.Profit)<.001 and coalesce(a.o,0)=m.Orders and coalesce(a.z,0)=m.Packs and coalesce(a.l,0)=m.Delayed and m.Target=t.target_inr''').fetchone()[0]
assert res==len(m)==2880
print('PASS | 2880 month-distributor groups match independent SQLite aggregation of invoice lines and targets. Unique keys and amount tests passed.')
for sql in ['select Year,round(sum(Net),2),round(sum(Profit),2),sum(Orders),sum(Delayed),sum(Target),sum(Packs),sum(Requested) from monthly group by Year','select state,round(sum(Net)-sum(Target),2) gap from monthly where Year=2025 group by state order by gap limit 3','select hub,count(distinct invoice) n,count(distinct case when late=1 then invoice end) l from sales join warehouse using(warehouse_id) group by hub order by 1.0*count(distinct case when late=1 then invoice end)/count(distinct invoice) desc limit 3','select category,round(sum(net),2),round(sum(profit),2) from sales join product using(sku) group by category']:
 print(sql);print(q(sql).fetchall())
