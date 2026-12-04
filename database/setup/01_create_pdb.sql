-- =====================================================
-- Name: Ishimwe Janvier
-- Student ID: 29129
-- Group: TUE
-- Project: EventStyle
-- Phase III - Task 1
-- Purpose: Create and open the project PDB
-- =====================================================

WHENEVER SQLERROR EXIT SQL.SQLCODE

SET ECHO OFF
SET VERIFY OFF

ALTER SESSION SET CONTAINER = CDB$ROOT;

ACCEPT admin_password CHAR PROMPT 'Enter PDB admin password: ' HIDE

CREATE PLUGGABLE DATABASE tue_29129_janvier_evtstyle_db
ADMIN USER janvier_admin
IDENTIFIED BY "&admin_password"
FILE_NAME_CONVERT = (
    'C:\USERS\HP\DOCUMENTS\ORADATA\ORCL\PDBSEED\',
    'C:\USERS\HP\DOCUMENTS\ORADATA\ORCL\EVTSTYLE\'
);

UNDEFINE admin_password

ALTER PLUGGABLE DATABASE tue_29129_janvier_evtstyle_db
OPEN READ WRITE;

ALTER PLUGGABLE DATABASE tue_29129_janvier_evtstyle_db
SAVE STATE;

SHOW PDBS;

SELECT SYSTIMESTAMP AS verification_time
FROM dual;