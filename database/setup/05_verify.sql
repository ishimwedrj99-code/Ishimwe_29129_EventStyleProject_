-- =====================================================
-- Name: Ishimwe Janvier
-- Student ID: 29129
-- Group: TUE
-- Project: EventStyle
-- Phase III - Task 6
-- Purpose: Verify database configuration
-- =====================================================
SET SQLBLANKLINES ON
SET LINESIZE 160
SET PAGESIZE 50

COLUMN name FORMAT A35
COLUMN con_name FORMAT A35
COLUMN username FORMAT A20
COLUMN tablespace_name FORMAT A20
COLUMN default_tablespace FORMAT A20
COLUMN temporary_tablespace FORMAT A22
COLUMN granted_role FORMAT A15
COLUMN autoextensible FORMAT A15

-- 1. Verify PDB status from the root container
ALTER SESSION SET CONTAINER = CDB$ROOT;

SELECT con_id, name, open_mode, restricted
FROM v$pdbs
WHERE name = 'TUE_29129_JANVIER_EVTSTYLE_DB';

-- 2. Verify saved state
SELECT con_name, state
FROM dba_pdb_saved_states
WHERE con_name = 'TUE_29129_JANVIER_EVTSTYLE_DB';

-- 3. Verify archive logging
SELECT name, open_mode, log_mode
FROM v$database;

ARCHIVE LOG LIST;

-- 4. Switch to the project PDB
ALTER SESSION SET CONTAINER =
    tue_29129_janvier_evtstyle_db;

SHOW CON_NAME;

-- 5. Verify administrator configuration
SELECT username, account_status,
       default_tablespace, temporary_tablespace
FROM dba_users
WHERE username = 'JANVIER_ADMIN';

-- 6. Verify administrator roles
SELECT granted_role, common
FROM dba_role_privs
WHERE grantee = 'JANVIER_ADMIN';

-- 7. Verify permanent and temporary tablespaces
SELECT f.tablespace_name,
       f.bytes / 1048576 AS size_mb,
       f.autoextensible,
       f.increment_by * t.block_size / 1048576 AS next_mb,
       f.maxbytes / 1048576 AS max_mb
FROM dba_data_files f
JOIN dba_tablespaces t
ON f.tablespace_name = t.tablespace_name
WHERE f.tablespace_name IN (
    'EVENTSTYLE_DATA', 'EVENTSTYLE_IDX'
)
UNION ALL
SELECT f.tablespace_name,
       f.bytes / 1048576,
       f.autoextensible,
       f.increment_by * t.block_size / 1048576,
       f.maxbytes / 1048576
FROM dba_temp_files f
JOIN dba_tablespaces t
ON f.tablespace_name = t.tablespace_name
WHERE f.tablespace_name = 'EVENTSTYLE_TEMP'
ORDER BY tablespace_name;

-- 8. Verify administrator quotas
SELECT username, tablespace_name, max_bytes
FROM dba_ts_quotas
WHERE username = 'JANVIER_ADMIN';

-- 9. Verify HTTPS port
SELECT DBMS_XDB_CONFIG.GETHTTPSPORT()
       AS https_port
FROM dual;

-- 10. Record verification context
SHOW CON_NAME;

SELECT SYSTIMESTAMP AS verification_time
FROM dual;