-- =====================================================
-- Name: Ishimwe Janvier
-- Student ID: 29129
-- Group: TUE
-- Project: EventStyle
-- Phase III - Task 3
-- Purpose: Configure project tablespaces
-- =====================================================

WHENEVER SQLERROR EXIT SQL.SQLCODE

-- Switch to the EventStyle PDB
ALTER SESSION SET CONTAINER =
    tue_29129_janvier_evtstyle_db;

SHOW CON_NAME;

-- 1. Create the data tablespace
CREATE TABLESPACE eventstyle_data
DATAFILE
'C:\USERS\HP\DOCUMENTS\ORADATA\ORCL\EVTSTYLE\eventstyle_data.dbf'
SIZE 100M
AUTOEXTEND ON NEXT 10M
MAXSIZE 1G;

-- 2. Create the index tablespace
CREATE TABLESPACE eventstyle_idx
DATAFILE
'C:\USERS\HP\DOCUMENTS\ORADATA\ORCL\EVTSTYLE\eventstyle_idx.dbf'
SIZE 50M
AUTOEXTEND ON NEXT 10M
MAXSIZE 500M;

-- 3. Create the temporary tablespace
CREATE TEMPORARY TABLESPACE eventstyle_temp
TEMPFILE
'C:\USERS\HP\DOCUMENTS\ORADATA\ORCL\EVTSTYLE\eventstyle_temp.dbf'
SIZE 50M
AUTOEXTEND ON NEXT 10M
MAXSIZE 500M;

-- 4. Configure the administrator
ALTER USER janvier_admin
DEFAULT TABLESPACE eventstyle_data
TEMPORARY TABLESPACE eventstyle_temp
QUOTA UNLIMITED ON eventstyle_data
QUOTA UNLIMITED ON eventstyle_idx;

-- 5. Verify created tablespaces
SELECT tablespace_name, contents, status
FROM dba_tablespaces
WHERE tablespace_name LIKE 'EVENTSTYLE%';

SELECT SYSTIMESTAMP AS verification_time
FROM dual;

-- Phase III - Task 5
-- Configure Enterprise Manager Express HTTPS port
-- Run as SYSDBA inside the project PDB.

ALTER SESSION SET CONTAINER =
    tue_29129_janvier_evtstyle_db;

EXEC DBMS_XDB_CONFIG.SETHTTPSPORT(5529);

SELECT DBMS_XDB_CONFIG.GETHTTPSPORT()
       AS https_port
FROM dual;

SHOW CON_NAME;

SELECT SYSTIMESTAMP AS verification_time
FROM dual;