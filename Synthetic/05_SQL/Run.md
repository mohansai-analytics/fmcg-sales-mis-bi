# PostgreSQL setup

From the project root, use psql with a role permitted to create a database. Use a fresh database name if navodaya_mis already exists. Script 01 creates it once. Script 02 creates the schema and imports local CSVs in one transaction. Use psql for the client-side copy commands. Scripts 03 to 05 check controls, analyse performance and create a distributor review view.

```bash
psql -X -v ON_ERROR_STOP=1 -d postgres -f 05_SQL/01_Create_Database.sql
for f in 05_SQL/0[2345]*.sql; do
  psql -X -v ON_ERROR_STOP=1 -d navodaya_mis -f "$f" || exit 1
done
```

Read 04 in order for monthly comparisons, quarterly state totals, within-category rankings, repeat outlets by rep, late orders by hub and states above mean state revenue. The first monthly and first twelve annual comparisons have no baseline. The last query in 05 should cover 2,880 distributor-months. Missing sales on a planned account count as zero. The source covers consecutive months. Add a calendar scaffold before using lag on sparse data.
