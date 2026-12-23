BEGIN;
CREATE TABLE territory(geo_id int PRIMARY KEY,state text NOT NULL,market text NOT NULL,UNIQUE(state,market));
CREATE TABLE warehouse(warehouse_id int PRIMARY KEY,hub text NOT NULL);
CREATE TABLE rep(rep_id int PRIMARY KEY,rep_name text NOT NULL);
CREATE TABLE product(sku int PRIMARY KEY,product text NOT NULL,category text NOT NULL,list_inr numeric(12,2) NOT NULL,cost_inr numeric(12,2) NOT NULL);
CREATE TABLE distributor(dist_id int PRIMARY KEY,distributor text NOT NULL,geo_id int NOT NULL REFERENCES territory,rep_id int NOT NULL REFERENCES rep,warehouse_id int NOT NULL REFERENCES warehouse,UNIQUE(dist_id,geo_id),UNIQUE(dist_id,geo_id,rep_id,warehouse_id));
CREATE TABLE outlet(outlet_id int PRIMARY KEY,outlet text NOT NULL,dist_id int NOT NULL REFERENCES distributor,channel text NOT NULL,UNIQUE(outlet_id,dist_id));
CREATE TABLE dates(day_id date PRIMARY KEY,month_start date NOT NULL,quarter_no int NOT NULL,week_monday date NOT NULL);
CREATE TABLE targets(month_start date REFERENCES dates,dist_id int,geo_id int NOT NULL,target_inr numeric(14,2) NOT NULL CHECK(target_inr>0),PRIMARY KEY(month_start,dist_id),FOREIGN KEY(dist_id,geo_id) REFERENCES distributor(dist_id,geo_id),CHECK(EXTRACT(day FROM month_start)=1));
CREATE TABLE sales(invoice text,line_no int CHECK(line_no>0),order_id text NOT NULL,order_date date NOT NULL REFERENCES dates,invoice_date date NOT NULL REFERENCES dates,dispatch_date date NOT NULL REFERENCES dates,geo_id int NOT NULL,dist_id int NOT NULL,outlet_id int NOT NULL,rep_id int NOT NULL,warehouse_id int NOT NULL,sku int NOT NULL REFERENCES product,requested int NOT NULL,packs int NOT NULL CHECK(packs>0),price numeric(12,2) NOT NULL CHECK(price>0),unit_cost numeric(12,2) NOT NULL CHECK(unit_cost>0),discount_bp int NOT NULL CHECK(discount_bp BETWEEN 0 AND 9999),state text NOT NULL,product text NOT NULL,gross numeric(14,2) NOT NULL,discount numeric(14,2) NOT NULL,net numeric(14,2) NOT NULL,cogs numeric(14,2) NOT NULL,profit numeric(14,2) NOT NULL,late int NOT NULL,month_start date NOT NULL,PRIMARY KEY(invoice,line_no),FOREIGN KEY(outlet_id,dist_id) REFERENCES outlet(outlet_id,dist_id),FOREIGN KEY(dist_id,geo_id,rep_id,warehouse_id) REFERENCES distributor(dist_id,geo_id,rep_id,warehouse_id),FOREIGN KEY(month_start,dist_id) REFERENCES targets(month_start,dist_id),CHECK(order_date<=invoice_date AND invoice_date<=dispatch_date AND requested>=packs),CHECK(month_start=date_trunc('month',invoice_date)::date),CHECK(gross=price*packs AND discount=round(gross*discount_bp/10000,2) AND net=gross-discount AND cogs=packs*unit_cost AND profit=net-cogs),CHECK(late=CASE WHEN dispatch_date-invoice_date>2 THEN 1 ELSE 0 END));
\copy territory FROM '02_Datasets/Master_Data/territory.csv' WITH (FORMAT csv, HEADER true)
\copy warehouse FROM '02_Datasets/Master_Data/warehouse.csv' WITH (FORMAT csv, HEADER true)
\copy rep FROM '02_Datasets/Master_Data/rep.csv' WITH (FORMAT csv, HEADER true)
\copy product FROM '02_Datasets/Master_Data/product.csv' WITH (FORMAT csv, HEADER true)
\copy distributor FROM '02_Datasets/Master_Data/distributor.csv' WITH (FORMAT csv, HEADER true)
\copy outlet FROM '02_Datasets/Master_Data/outlet.csv' WITH (FORMAT csv, HEADER true)
\copy dates FROM '02_Datasets/Master_Data/dates.csv' WITH (FORMAT csv, HEADER true)
\copy targets FROM '02_Datasets/Master_Data/targets.csv' WITH (FORMAT csv, HEADER true)
\copy sales FROM '02_Datasets/Cleaned/sales.csv' WITH (FORMAT csv, HEADER true)
COMMIT;
