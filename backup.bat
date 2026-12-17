@ECHO OFF
REM Backup pentru tabelele aplicatiei albume: genereaza comenzi INSERT in backup.sql
IF EXIST backup.sql DEL backup.sql
SET /P PGPASSWORD=Parola pentru metalshop_user: 
SET PG_DUMP="C:\Program Files\PostgreSQL\18\bin\pg_dump.exe"
ECHO Realizam procesarea tabelelor
(FOR %%t IN ("albume_trupa" "albume_casadiscuri" "albume_genmuzical" "albume_album" "albume_album_genuri" "albume_colectie" "albume_colectie_albume" "albume_piesaalbum") DO (
    ECHO Tabelul %%t
    %PG_DUMP% --column-inserts --data-only --inserts -h localhost -U metalshop_user -p 5432 --schema django -d metalshop_db -t %%t >> backup.sql
))
SET PGPASSWORD=
ECHO Backup terminat: backup.sql