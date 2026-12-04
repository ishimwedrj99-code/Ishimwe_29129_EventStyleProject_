-- =====================================================
-- Name: Ishimwe Janvier
-- Student ID: 29129
-- Group: TUE
-- Project: EventStyle
-- Phase III - Task 4
-- Purpose: Configure CDB archive logging
-- =====================================================

-- Archive logging operates at the CDB level.
-- All PDBs share the CDB's online redo log infrastructure.
-- Therefore, archive mode cannot be configured separately
-- for an individual PDB.

-- Run only on the authorized local Oracle installation.
-- Connect as SYSDBA to CDB$ROOT.
-- Ensure the archive directory exists before execution.

WHENEVER SQLERROR EXIT SQL.SQLCODE

-- 1. Inspect original configuration
SHOW CON_NAME;
ARCHIVE LOG LIST;

-- 2. Shut down and mount the database
SHUTDOWN IMMEDIATE;
STARTUP MOUNT;

-- At this stage, take and validate a consistent RMAN
-- backup before proceeding with the configuration change.
PAUSE Confirm successful backup before pressing Enter.

-- 3. Configure archive destination
ALTER SYSTEM SET LOG_ARCHIVE_DEST_1 =
'LOCATION=C:\Users\HP\Documents\ORADATA\ORCL\ARCHIVELOG'
SCOPE=BOTH;

-- 4. Enable archive logging
ALTER DATABASE ARCHIVELOG;

-- 5. Open the database
ALTER DATABASE OPEN;

-- 6. Force archival for verification
ALTER SYSTEM ARCHIVE LOG CURRENT;

-- 7. Verify the configuration
ARCHIVE LOG LIST;

SELECT name, open_mode, log_mode
FROM v$database;

SHOW PDBS;

SELECT SYSTIMESTAMP AS verification_time
FROM dual;

-- Take a new RMAN backup after enabling ARCHIVELOG.