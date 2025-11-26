# Data Vault 2.0 Model

## Overview

AutoVault implements a complete Data Vault 2.0 model for tracking vehicle manufacturing from order to delivery. The model separates:

- **Hubs**: Business keys (unique identifiers)
- **Links**: Relationships between business entities
- **Satellites**: Descriptive attributes with full history

## Entity Relationship Diagram

```mermaid
erDiagram
    HUB_CUSTOMER ||--o{ LINK_ORDER : places
    HUB_CUSTOMER {
        string customer_hk PK
        string customer_id BK
        datetime load_dts
        string record_source
    }

    HUB_VEHICLE ||--o{ LINK_ORDER : contains
    HUB_VEHICLE {
        string vehicle_hk PK
        string vin BK
        datetime load_dts
        string record_source
    }

    HUB_ORDER ||--o{ LINK_ORDER : is
    HUB_ORDER {
        string order_hk PK
        string order_number BK
        datetime load_dts
        string record_source
    }

    LINK_ORDER {
        string order_lk PK
        string customer_hk FK
        string vehicle_hk FK
        string order_hk FK
        datetime load_dts
        string record_source
    }

    HUB_VEHICLE ||--o{ LINK_BOM : requires
    HUB_PART ||--o{ LINK_BOM : used_in
    HUB_PART {
        string part_hk PK
        string part_number BK
        datetime load_dts
        string record_source
    }

    LINK_BOM {
        string bom_lk PK
        string vehicle_hk FK
        string part_hk FK
        datetime load_dts
        string record_source
    }

    HUB_PART ||--o{ LINK_PART_SUPPLIER : supplied_by
    HUB_SUPPLIER ||--o{ LINK_PART_SUPPLIER : supplies
    HUB_SUPPLIER {
        string supplier_hk PK
        string supplier_id BK
        datetime load_dts
        string record_source
    }

    HUB_VEHICLE ||--o{ LINK_ASSEMBLY : built_at
    HUB_STATION ||--o{ LINK_ASSEMBLY : processes
    HUB_STATION {
        string station_hk PK
        string station_code BK
        datetime load_dts
        string record_source
    }

    LINK_ASSEMBLY {
        string assembly_lk PK
        string vehicle_hk FK
        string station_hk FK
        string part_hk FK
        datetime load_dts
        string record_source
    }

    HUB_VEHICLE ||--o{ LINK_DELIVERY : delivered
    HUB_CUSTOMER ||--o{ LINK_DELIVERY : receives

    LINK_DELIVERY {
        string delivery_lk PK
        string vehicle_hk FK
        string customer_hk FK
        datetime load_dts
        string record_source
    }
```

## Satellite Relationships

```mermaid
flowchart TB
    subgraph Hubs
        HC[HUB_CUSTOMER]
        HV[HUB_VEHICLE]
        HO[HUB_ORDER]
        HP[HUB_PART]
        HS[HUB_SUPPLIER]
        HST[HUB_STATION]
    end

    subgraph Satellites
        SC[SAT_CUSTOMER<br/>name, email, phone, address]
        SV[SAT_VEHICLE<br/>model, color, options, status]
        SO[SAT_ORDER<br/>status, price, dates]
        SP[SAT_PART<br/>description, category, cost]
        SS[SAT_SUPPLIER<br/>name, rating, lead_time]
        SST[SAT_STATION<br/>name, capacity, cycle_time]
    end

    subgraph Link_Satellites
        SLA[SAT_LINK_ASSEMBLY<br/>duration, result, worker]
        SLD[SAT_LINK_DELIVERY<br/>carrier, tracking, signature]
        SLB[SAT_LINK_BOM<br/>quantity, effectivity]
    end

    HC --> SC
    HV --> SV
    HO --> SO
    HP --> SP
    HS --> SS
    HST --> SST
```

## Hub Tables

| Hub | Business Key | Description |
|-----|--------------|-------------|
| HUB_CUSTOMER | customer_id | Unique customer identifier |
| HUB_VEHICLE | vin | Vehicle Identification Number (17 chars) |
| HUB_ORDER | order_number | Order reference number |
| HUB_PART | part_number | Part/component identifier |
| HUB_SUPPLIER | supplier_id | Supplier identifier |
| HUB_STATION | station_code | Assembly station code |

### Hub Column Pattern

All hubs follow this pattern:

| Column | Type | Description |
|--------|------|-------------|
| {entity}_HK | VARCHAR(32) | Hash key (MD5 of business key) |
| {entity}_BK | VARCHAR | Business key |
| LOAD_DTS | TIMESTAMP_NTZ | Load timestamp |
| RECORD_SOURCE | VARCHAR | Source system identifier |

## Link Tables

| Link | Connected Hubs | Description |
|------|----------------|-------------|
| LINK_ORDER | Customer, Vehicle, Order | Customer places order for vehicle |
| LINK_BOM | Vehicle, Part | Bill of Materials - parts needed |
| LINK_PART_SUPPLIER | Part, Supplier | Supplier provides part |
| LINK_ASSEMBLY | Vehicle, Station, Part | Assembly event at station |
| LINK_DELIVERY | Vehicle, Customer | Delivery to customer |

## Satellite Tables

| Satellite | Parent | Key Attributes |
|-----------|--------|----------------|
| SAT_CUSTOMER | HUB_CUSTOMER | first_name, last_name, email, phone, address |
| SAT_VEHICLE | HUB_VEHICLE | model, color, options (JSON), status, config_hash |
| SAT_ORDER | HUB_ORDER | status, total_price, order_date, estimated_delivery |
| SAT_PART | HUB_PART | name, description, category, unit_cost, weight_kg |
| SAT_SUPPLIER | HUB_SUPPLIER | name, country, rating, avg_lead_time_days |
| SAT_STATION | HUB_STATION | name, description, sequence_order, cycle_time_min |
| SAT_LINK_ASSEMBLY | LINK_ASSEMBLY | start_time, end_time, result, worker_id, notes |
| SAT_LINK_DELIVERY | LINK_DELIVERY | carrier, tracking_number, shipped_at, delivered_at, signature |
| SAT_LINK_BOM | LINK_BOM | quantity, effective_from, effective_to |

### Satellite Column Pattern

All satellites follow this pattern:

| Column | Type | Description |
|--------|------|-------------|
| {parent}_HK | VARCHAR(32) | Parent hub/link hash key |
| LOAD_DTS | TIMESTAMP_NTZ | Load timestamp (part of PK) |
| LOAD_END_DTS | TIMESTAMP_NTZ | End timestamp (NULL if current) |
| RECORD_SOURCE | VARCHAR | Source system identifier |
| HASH_DIFF | VARCHAR(32) | Hash of attribute values |
| ... | ... | Entity-specific attributes |

## Assembly Pipeline

```mermaid
flowchart LR
    S1[1. CHASSIS<br/>Frame Assembly<br/>45 min] --> S2[2. POWER<br/>Powertrain<br/>60 min]
    S2 --> S3[3. BODY<br/>Body Panels<br/>40 min]
    S3 --> S4[4. PAINT<br/>Paint Shop<br/>90 min]
    S4 --> S5[5. INTERIOR<br/>Interior Install<br/>55 min]
    S5 --> S6[6. ELECTRIC<br/>Electrical<br/>50 min]
    S6 --> S7[7. FINAL<br/>Final Assembly<br/>35 min]
    S7 --> S8[8. QC<br/>Quality Check<br/>30 min]

    style S1 fill:#ffecb3
    style S8 fill:#c8e6c9
```

## Data Flow Example

When an order is placed, the following records are created:

```mermaid
sequenceDiagram
    participant App
    participant Hub as Hubs
    participant Link as Links
    participant Sat as Satellites

    App->>Hub: INSERT HUB_CUSTOMER (customer_id)
    App->>Sat: INSERT SAT_CUSTOMER (name, email, etc.)

    App->>Hub: INSERT HUB_VEHICLE (VIN)
    App->>Sat: INSERT SAT_VEHICLE (model, color, status)

    App->>Hub: INSERT HUB_ORDER (order_number)
    App->>Sat: INSERT SAT_ORDER (price, status)

    App->>Link: INSERT LINK_ORDER (customer+vehicle+order)

    loop 87 Parts
        App->>Link: INSERT LINK_BOM (vehicle+part)
        App->>Sat: INSERT SAT_LINK_BOM (quantity)
    end
```

## Point-in-Time Queries

Data Vault enables point-in-time queries:

```sql
-- Get vehicle status at a specific point in time
SELECT sv.*
FROM SAT_VEHICLE sv
WHERE sv.VEHICLE_HK = :vehicle_hk
  AND sv.LOAD_DTS <= :point_in_time
  AND (sv.LOAD_END_DTS IS NULL OR sv.LOAD_END_DTS > :point_in_time);
```

## History Tracking

Satellites never update - they only insert new records:

```mermaid
gantt
    title Vehicle Status History
    dateFormat YYYY-MM-DD HH:mm
    section SAT_VEHICLE
    ORDERED        :a1, 2025-01-01 09:00, 2h
    IN_PRODUCTION  :a2, after a1, 8h
    QC_PASSED      :a3, after a2, 1h
    READY          :a4, after a3, 2h
    SHIPPED        :a5, after a4, 24h
    DELIVERED      :a6, after a5, 1h
```
