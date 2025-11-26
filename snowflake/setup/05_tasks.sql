-- ============================================
-- AutoVault - Tasks (Scheduled Jobs)
-- Automated Data Processing
-- ============================================

USE SCHEMA AUTOVAULT.RAW_VAULT;

-- ============================================
-- MART REFRESH TASKS
-- ============================================

-- Task to refresh customer mart
CREATE OR REPLACE TASK TSK_REFRESH_CUSTOMER_MART
    WAREHOUSE = AUTOVAULT_WH
    SCHEDULE = '1 MINUTE'
    COMMENT = 'Refresh customer 360 mart with latest data'
AS
    -- Placeholder for mart refresh logic
    -- In production, this would merge new data from streams
    SELECT 1;

-- Task to refresh production dashboard
CREATE OR REPLACE TASK TSK_REFRESH_PRODUCTION_MART
    WAREHOUSE = AUTOVAULT_WH
    SCHEDULE = '1 MINUTE'
    COMMENT = 'Refresh production dashboard with real-time assembly data'
AS
    -- Process assembly stream updates
    SELECT 1;

-- ============================================
-- DELIVERY PROCESSING TASK
-- ============================================

-- Task to check and process deliveries
CREATE OR REPLACE TASK TSK_CHECK_DELIVERY
    WAREHOUSE = AUTOVAULT_WH
    SCHEDULE = '5 MINUTE'
    COMMENT = 'Process delivery confirmations and update order status'
AS
    -- Process delivery stream and update order statuses
    SELECT 1;

-- ============================================
-- PIT TABLE MAINTENANCE
-- ============================================

-- Task to maintain PIT tables
CREATE OR REPLACE TASK TSK_MAINTAIN_PIT
    WAREHOUSE = AUTOVAULT_WH
    SCHEDULE = '60 MINUTE'
    COMMENT = 'Generate hourly snapshots for PIT tables'
AS
    -- Generate PIT snapshots
    SELECT 1;

-- ============================================
-- ENABLE TASKS (run manually when ready)
-- ============================================

-- ALTER TASK TSK_REFRESH_CUSTOMER_MART RESUME;
-- ALTER TASK TSK_REFRESH_PRODUCTION_MART RESUME;
-- ALTER TASK TSK_CHECK_DELIVERY RESUME;
-- ALTER TASK TSK_MAINTAIN_PIT RESUME;
