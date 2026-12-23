# Verification and reproducibility
Running Documentation/rebuild.py in a copy reprocesses the 23 December 2026 Raw_Data snapshot and recreates the three CSVs in Cleaned_Data. Rebuilding produced identical bytes for all three. The source uses US national figures. Each line of the public observation table has one unique series and date. Month or quarter starts are used throughout. Series are matched by date before deriving the business indicator. See Sources.md for names and units.

Public PostgreSQL database mis_1 uses the scripts in Database and SQL_Queries. No service, user account or database credentials are bundled. The data are portable CSV exports. SQL was executed locally using the PostgreSQL single-user backend. Copy paths were adjusted for that backend. Client connection and GUI behavior remain untested.

The company case has a separate analytical scope. Its PostgreSQL installation and reporting workbook are in Synthetic/05_SQL and Synthetic/03_Excel. The older five-page Power BI project is also included separately.

Excel Performance uses a prepared period table derived from public inputs. Raw provides the observations behind the PivotTable. Performance is a separate snapshot. A raw edit alone will not rebuild it. The inventory ratio and retail margin have different units from monetary series. The retail change column is the difference in margins, expressed in percentage points. Reports are standalone PDFs. Excel images are workbook renders. Power BI project data are embedded via Power Query. Native desktop execution and screenshots remain outstanding.
