-- =====================================================
-- Name: Ishimwe Janvier 
-- Student ID: 29129
-- Group: TUE
-- Project: EventStyle
-- Phase III - Task 2
-- Purpose: Configure the local PDB administrator
-- =====================================================

WHENEVER SQLERROR EXIT SQL.SQLCODE

-- Switch to the project PDB
ALTER SESSION SET CONTAINER =
    tue_29129_janvier_evtstyle_db;

SHOW CON_NAME;

-- Verify the existing administrator
SELECT username, account_status, common
FROM dba_users
WHERE username = 'JANVIER_ADMIN';

-- Grant the required local privileges
GRANT DBA TO janvier_admin CONTAINER = CURRENT;

-- Verify granted roles
SELECT grantee, granted_role, common
FROM dba_role_privs
WHERE grantee = 'JANVIER_ADMIN';

-- Record verification time
SELECT SYSTIMESTAMP AS verification_time
FROM dual;