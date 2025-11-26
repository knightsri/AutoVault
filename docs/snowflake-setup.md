# Snowflake Setup Guide

## Overview

AutoVault can run in two modes:
1. **Demo Mode** (default): No Snowflake required - uses in-memory simulation
2. **Production Mode**: Optionally connects to Snowflake for persistent storage

## Architecture

```mermaid
flowchart TB
    subgraph Snowflake["Snowflake Database"]
        subgraph DB["AUTOVAULT Database"]
            RAW[RAW_VAULT Schema]
            BV[BUSINESS_VAULT Schema]
            MART[MARTS Schema]
            STG[STAGING Schema]
            REF[REFERENCE Schema]
        end

        WH[AUTOVAULT_WH Warehouse]
    end

    subgraph Objects["Key Objects"]
        Hubs[6 Hubs]
        Links[5 Links]
        Sats[10 Satellites]
        Streams[5 Streams]
        Tasks[4 Tasks]
        DynTbl[3 Dynamic Tables]
    end

    RAW --> Hubs
    RAW --> Links
    RAW --> Sats
    RAW --> Streams
    BV --> Tasks
    MART --> DynTbl
```

## Prerequisites

- Snowflake account with ACCOUNTADMIN or equivalent privileges
- Python 3.9+ with `snowflake-connector-python` installed

## Quick Setup

```bash
# Set environment variables
export SNOWFLAKE_ACCOUNT=your_account
export SNOWFLAKE_USER=your_user
export SNOWFLAKE_PASSWORD=your_password

# Run setup script
python scripts/setup_snowflake.py
```

## Manual Setup

### Step 1: Database and Schemas

```sql
-- snowflake/setup/00_database.sql

-- Create warehouse
CREATE WAREHOUSE IF NOT EXISTS AUTOVAULT_WH
    WAREHOUSE_SIZE = 'X-SMALL'
    AUTO_SUSPEND = 60
    AUTO_RESUME = TRUE;

-- Create database
CREATE DATABASE IF NOT EXISTS AUTOVAULT;

-- Create schemas
CREATE SCHEMA IF NOT EXISTS AUTOVAULT.RAW_VAULT;
CREATE SCHEMA IF NOT EXISTS AUTOVAULT.BUSINESS_VAULT;
CREATE SCHEMA IF NOT EXISTS AUTOVAULT.MARTS;
CREATE SCHEMA IF NOT EXISTS AUTOVAULT.STAGING;
CREATE SCHEMA IF NOT EXISTS AUTOVAULT.REFERENCE;
```

### Step 2: Raw Vault Tables

```sql
-- snowflake/setup/01_raw_vault.sql

-- Hubs
CREATE TABLE HUB_CUSTOMER (
    CUSTOMER_HK VARCHAR(32) NOT NULL PRIMARY KEY,
    CUSTOMER_ID VARCHAR(50) NOT NULL,
    LOAD_DTS TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP(),
    RECORD_SOURCE VARCHAR(100)
);

-- Similar for HUB_VEHICLE, HUB_ORDER, HUB_PART, HUB_SUPPLIER, HUB_STATION

-- Links
CREATE TABLE LINK_ORDER (
    ORDER_LK VARCHAR(32) NOT NULL PRIMARY KEY,
    CUSTOMER_HK VARCHAR(32) REFERENCES HUB_CUSTOMER,
    VEHICLE_HK VARCHAR(32) REFERENCES HUB_VEHICLE,
    ORDER_HK VARCHAR(32) REFERENCES HUB_ORDER,
    LOAD_DTS TIMESTAMP_NTZ,
    RECORD_SOURCE VARCHAR(100)
);

-- Satellites
CREATE TABLE SAT_CUSTOMER (
    CUSTOMER_HK VARCHAR(32) NOT NULL,
    LOAD_DTS TIMESTAMP_NTZ NOT NULL,
    LOAD_END_DTS TIMESTAMP_NTZ,
    RECORD_SOURCE VARCHAR(100),
    HASH_DIFF VARCHAR(32),
    FIRST_NAME VARCHAR(100),
    LAST_NAME VARCHAR(100),
    EMAIL VARCHAR(255),
    PHONE VARCHAR(50),
    ADDRESS VARCHAR(500),
    PRIMARY KEY (CUSTOMER_HK, LOAD_DTS)
);
```

### Step 3: Seed Data

```sql
-- snowflake/setup/07_seed_data.sql

-- Seed stations
INSERT INTO HUB_STATION VALUES
    (MD5('CHASSIS'), 'CHASSIS', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    (MD5('POWER'), 'POWER', CURRENT_TIMESTAMP(), 'SEED_DATA'),
    -- ... etc
;

INSERT INTO SAT_STATION VALUES
    (MD5('CHASSIS'), CURRENT_TIMESTAMP(), NULL, 'SEED_DATA', MD5('...'),
     'Frame Assembly', 'Vehicle frame and structural components', 1, 45),
    -- ... etc
;
```

### Step 4: Streams and Tasks

```sql
-- snowflake/setup/04_streams.sql

CREATE STREAM STM_SAT_ORDER ON TABLE SAT_ORDER;
CREATE STREAM STM_SAT_VEHICLE ON TABLE SAT_VEHICLE;
CREATE STREAM STM_LINK_ASSEMBLY ON TABLE LINK_ASSEMBLY APPEND_ONLY = TRUE;

-- snowflake/setup/05_tasks.sql

CREATE TASK TSK_REFRESH_CUSTOMER_MART
    WAREHOUSE = AUTOVAULT_WH
    SCHEDULE = '1 MINUTE'
AS
    -- Refresh logic here
;
```

### Step 5: Dynamic Tables

```sql
-- snowflake/setup/06_dynamic_tables.sql

CREATE DYNAMIC TABLE DT_ORDER_STATUS
    TARGET_LAG = '1 minute'
    WAREHOUSE = AUTOVAULT_WH
AS
SELECT
    ho.ORDER_NUMBER,
    sc.FIRST_NAME || ' ' || sc.LAST_NAME AS CUSTOMER_NAME,
    hv.VIN,
    sv.MODEL_NAME,
    so.STATUS
FROM HUB_ORDER ho
JOIN LINK_ORDER lo ON ho.ORDER_HK = lo.ORDER_HK
-- ... etc
;
```

## Environment Variables

Create a `.env` file:

```bash
# Snowflake Connection
SNOWFLAKE_ACCOUNT=your_account.region
SNOWFLAKE_USER=your_username
SNOWFLAKE_PASSWORD=your_password
SNOWFLAKE_WAREHOUSE=AUTOVAULT_WH
SNOWFLAKE_DATABASE=AUTOVAULT
SNOWFLAKE_ROLE=AUTOVAULT_ADMIN

# App Configuration
AUTOVAULT_MODE=production
```

## Object Inventory

### Hubs (6)

| Table | Business Key |
|-------|--------------|
| HUB_CUSTOMER | customer_id |
| HUB_VEHICLE | vin |
| HUB_ORDER | order_number |
| HUB_PART | part_number |
| HUB_SUPPLIER | supplier_id |
| HUB_STATION | station_code |

### Links (5)

| Table | Connected Hubs |
|-------|----------------|
| LINK_ORDER | Customer, Vehicle, Order |
| LINK_BOM | Vehicle, Part |
| LINK_PART_SUPPLIER | Part, Supplier |
| LINK_ASSEMBLY | Vehicle, Station, Part |
| LINK_DELIVERY | Vehicle, Customer |

### Satellites (10)

| Table | Parent |
|-------|--------|
| SAT_CUSTOMER | HUB_CUSTOMER |
| SAT_VEHICLE | HUB_VEHICLE |
| SAT_ORDER | HUB_ORDER |
| SAT_PART | HUB_PART |
| SAT_SUPPLIER | HUB_SUPPLIER |
| SAT_STATION | HUB_STATION |
| SAT_LINK_ASSEMBLY | LINK_ASSEMBLY |
| SAT_LINK_DELIVERY | LINK_DELIVERY |
| SAT_LINK_BOM | LINK_BOM |

### Streams (5)

| Stream | Source |
|--------|--------|
| STM_SAT_ORDER | SAT_ORDER |
| STM_SAT_VEHICLE | SAT_VEHICLE |
| STM_LINK_ASSEMBLY | LINK_ASSEMBLY |
| STM_LINK_DELIVERY | LINK_DELIVERY |
| STM_SAT_LINK_ASSEMBLY | SAT_LINK_ASSEMBLY |

### Tasks (4)

| Task | Schedule |
|------|----------|
| TSK_REFRESH_CUSTOMER_MART | 1 minute |
| TSK_REFRESH_PRODUCTION_MART | 1 minute |
| TSK_CHECK_DELIVERY | 5 minutes |
| TSK_MAINTAIN_PIT | 60 minutes |

### Dynamic Tables (3)

| Table | Lag |
|-------|-----|
| DT_ORDER_STATUS | 1 minute |
| DT_PRODUCTION_LINE | 1 minute |
| DT_VEHICLE_PROGRESS | 1 minute |

## Sample Queries

### Customer 360

```sql
SELECT * FROM AUTOVAULT.MARTS.VW_CUSTOMER_360
WHERE CUSTOMER_ID = 'CUST-2025-001';
```

### Vehicle History

```sql
SELECT
    hv.VIN,
    sv.STATUS,
    sv.LOAD_DTS,
    sv.LOAD_END_DTS
FROM AUTOVAULT.RAW_VAULT.HUB_VEHICLE hv
JOIN AUTOVAULT.RAW_VAULT.SAT_VEHICLE sv ON hv.VEHICLE_HK = sv.VEHICLE_HK
WHERE hv.VIN = '1AV2B3C4D5E6F7G8H'
ORDER BY sv.LOAD_DTS;
```

### Production Dashboard

```sql
SELECT * FROM AUTOVAULT.MARTS.VW_PRODUCTION_DASHBOARD;
```

## Troubleshooting

### Connection Issues

```bash
# Test connection
python -c "
import snowflake.connector
conn = snowflake.connector.connect(
    account='your_account',
    user='your_user',
    password='your_password'
)
print(conn.cursor().execute('SELECT CURRENT_VERSION()').fetchone())
"
```

### Permission Errors

```sql
-- Grant necessary permissions
GRANT USAGE ON WAREHOUSE AUTOVAULT_WH TO ROLE your_role;
GRANT ALL ON DATABASE AUTOVAULT TO ROLE your_role;
GRANT ALL ON ALL SCHEMAS IN DATABASE AUTOVAULT TO ROLE your_role;
```

### Reset Database

```sql
-- Drop and recreate
DROP DATABASE IF EXISTS AUTOVAULT;
-- Re-run setup scripts
```
