BEGIN;
CREATE TABLE series(series_id text PRIMARY KEY,label text UNIQUE NOT NULL,unit text NOT NULL);
CREATE TABLE observations(period date NOT NULL CHECK(extract(day from period)=1),series_id text REFERENCES series,amount numeric(30,12) NOT NULL,PRIMARY KEY(period,series_id));
\copy series FROM 'Cleaned_Data/series.csv' WITH (FORMAT CSV, HEADER true)
\copy observations FROM 'Cleaned_Data/observations.csv' WITH (FORMAT CSV, HEADER true)
COMMIT;
