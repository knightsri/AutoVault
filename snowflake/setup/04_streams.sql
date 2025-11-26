-- ============================================
-- AutoVault - Streams (CDC)
-- Change Data Capture for Real-time Processing
-- ============================================

USE SCHEMA AUTOVAULT.RAW_VAULT;

-- ============================================
-- STREAMS ON SATELLITES
-- ============================================

-- Stream on SAT_ORDER for status changes
CREATE OR REPLACE STREAM STM_SAT_ORDER
ON TABLE SAT_ORDER
APPEND_ONLY = FALSE
COMMENT = 'Captures order status changes for downstream processing';

-- Stream on SAT_VEHICLE for vehicle status changes
CREATE OR REPLACE STREAM STM_SAT_VEHICLE
ON TABLE SAT_VEHICLE
APPEND_ONLY = FALSE
COMMENT = 'Captures vehicle status changes for production tracking';

-- ============================================
-- STREAMS ON LINKS
-- ============================================

-- Stream on LINK_ASSEMBLY for new assembly events
CREATE OR REPLACE STREAM STM_LINK_ASSEMBLY
ON TABLE LINK_ASSEMBLY
APPEND_ONLY = TRUE
COMMENT = 'Captures new assembly events for production dashboard';

-- Stream on LINK_DELIVERY for delivery tracking
CREATE OR REPLACE STREAM STM_LINK_DELIVERY
ON TABLE LINK_DELIVERY
APPEND_ONLY = TRUE
COMMENT = 'Captures new delivery events for logistics';

-- Stream on SAT_LINK_ASSEMBLY for assembly completions
CREATE OR REPLACE STREAM STM_SAT_LINK_ASSEMBLY
ON TABLE SAT_LINK_ASSEMBLY
APPEND_ONLY = FALSE
COMMENT = 'Captures assembly status updates';
