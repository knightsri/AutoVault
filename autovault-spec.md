# AutoVault - Data Vault 2.0 in Motion

A self-demonstrating Streamlit application showcasing Data Vault 2.0 methodology through a car manufacturing scenario.

---

## 🤖 Claude Code Build Instructions

**This specification is designed for autonomous implementation. Build the complete project without asking clarifying questions.**

### Build Order

Execute in this exact sequence:

1. **Project Setup**
   - Create directory structure as defined in "Directory Structure" section
   - Create `requirements.txt`, `.env.example`, `.gitignore`
   - Create all `__init__.py` files

2. **Configuration Layer**
   - `app/config.py` - All constants (VEHICLE_MODELS, COLORS, OPTIONS, STATIONS)
   - Reference data as Python dicts, not external JSON files

3. **Snowflake DDL**
   - `snowflake/setup/00_database.sql` - Database, schemas, warehouse, roles
   - `snowflake/setup/01_raw_vault.sql` - All Hubs, Links, Satellites with constraints
   - `snowflake/setup/07_seed_data.sql` - Stations, suppliers, parts seed data

4. **Demo Engine**
   - `app/demo/steps.py` - All 16 step definitions with narration and DV insights
   - `app/demo/engine.py` - Step execution, visualization rendering, data simulation

5. **UI Pages (Production Mode)**
   - `app/ui/pages/configure.py` - Vehicle configurator
   - `app/ui/pages/orders.py` - Order tracking with assembly progress
   - `app/ui/pages/production.py` - Factory floor dashboard
   - `app/ui/pages/analytics.py` - Data Vault explorer and audit trail

6. **Main Application**
   - `app/main.py` - Streamlit entry point with mode toggle, header, routing

7. **Documentation**
   - `README.md` - Setup instructions, architecture overview

### Implementation Guidelines

- **No external API calls required** - Simulate Snowflake interactions in-memory for demo
- **Session state for persistence** - Use `st.session_state` for all runtime data
- **Self-contained visualizations** - Use Streamlit native components + HTML/CSS
- **Demo mode must auto-advance** - Implement timer-based step progression
- **All 16 demo steps must render** - Each with unique visualization and narration
- **Record counters must update** - Show Data Vault table counts incrementing

### Decision Rules (No Questions Needed)

| If you encounter... | Do this... |
|---------------------|------------|
| Missing detail | Use reasonable defaults from spec context |
| Multiple approaches | Choose simplest that meets requirements |
| Snowflake connection | Mock it - app must run without real Snowflake |
| Complex visualization | Use Streamlit columns + markdown + HTML |
| Animation needs | Use `st.empty()` + `time.sleep()` pattern |
| Unclear UI layout | Follow the "UI Layout" Mermaid diagram |

### Validation Checklist

Before considering complete, verify:

- [ ] `streamlit run app/main.py` launches without errors
- [ ] Demo mode cycles through all 16 steps
- [ ] Play/Pause/Next/Previous controls work
- [ ] Record counters increment during demo
- [ ] Production mode shows all 4 tabs
- [ ] Vehicle configurator calculates price correctly
- [ ] Assembly progress bar renders with 8 stations
- [ ] Data Vault Explorer shows schema tables

### File Size Targets

| File | Approximate Lines |
|------|-------------------|
| config.py | 80-120 |
| main.py | 150-250 |
| demo/steps.py | 150-200 |
| demo/engine.py | 300-450 |
| ui/pages/configure.py | 100-150 |
| ui/pages/orders.py | 120-180 |
| ui/pages/production.py | 80-120 |
| ui/pages/analytics.py | 200-300 |
| 01_raw_vault.sql | 250-350 |

---

## Overview

AutoVault tells the story of a customer configuring, ordering, and receiving a custom-built vehicle. The application runs in two modes:

- **Demo Mode**: Self-running narrated walkthrough teaching Data Vault 2.0 concepts
- **Production Mode**: Interactive application for orders and tracking

## Business Flow

```mermaid
flowchart LR
    A[Customer\nConfigures] --> B[Order\nPlaced]
    B --> C[VIN\nAssigned]
    C --> D[Build\nStarts]
    D --> E[Assembly\nStages]
    E --> F[Quality\nCheck]
    F --> G[Ship]
    G --> H[Delivery\nConfirmed]
    
    style A fill:#e1f5fe
    style H fill:#c8e6c9
```

## Application Architecture

```mermaid
flowchart TB
    subgraph Streamlit["Streamlit Application"]
        UI[UI Layer]
        Demo[Demo Engine]
        Sim[Simulation Engine]
    end
    
    subgraph Snowflake["Snowflake"]
        subgraph RV["Raw Vault"]
            Hubs[Hubs]
            Links[Links]
            Sats[Satellites]
        end
        subgraph BV["Business Vault"]
            PIT[PIT Tables]
            Bridge[Bridges]
        end
        subgraph IM["Information Marts"]
            CustMart[Customer View]
            OpsMart[Operations View]
        end
        Streams[Streams]
        Tasks[Tasks]
        DynTbl[Dynamic Tables]
    end
    
    UI --> Demo
    Demo --> Sim
    Sim --> RV
    RV --> Streams
    Streams --> Tasks
    Tasks --> BV
    BV --> DynTbl
    DynTbl --> IM
    IM --> UI
```

## Data Vault Model

### Entity Relationship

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
        int quantity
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

### Satellite Relationships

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
        SC[SAT_CUSTOMER\nname, email, phone]
        SV[SAT_VEHICLE\nmodel, color, options, status]
        SO[SAT_ORDER\nstatus, price, dates]
        SP[SAT_PART\ndescription, category, specs]
        SS[SAT_SUPPLIER\nname, rating, lead_time]
        SST[SAT_STATION\nname, capacity, status]
    end
    
    subgraph Link_Satellites
        SLA[SAT_LINK_ASSEMBLY\nduration, result, worker]
        SLD[SAT_LINK_DELIVERY\ncarrier, tracking, confirmed_at]
    end
    
    HC --> SC
    HV --> SV
    HO --> SO
    HP --> SP
    HS --> SS
    HST --> SST
```

## Hubs

| Hub | Business Key | Description |
|-----|--------------|-------------|
| HUB_CUSTOMER | customer_id | Unique customer identifier |
| HUB_VEHICLE | vin | Vehicle Identification Number |
| HUB_ORDER | order_number | Order reference number |
| HUB_PART | part_number | Part/component identifier |
| HUB_SUPPLIER | supplier_id | Supplier identifier |
| HUB_STATION | station_code | Assembly station code |

## Links

| Link | Connected Hubs | Description |
|------|----------------|-------------|
| LINK_ORDER | Customer, Vehicle, Order | Customer places order for vehicle |
| LINK_BOM | Vehicle, Part | Bill of Materials - parts needed |
| LINK_PART_SUPPLIER | Part, Supplier | Which supplier provides which part |
| LINK_ASSEMBLY | Vehicle, Station, Part | Assembly event at station |
| LINK_DELIVERY | Vehicle, Customer | Delivery of vehicle to customer |

## Satellites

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

## Vehicle Models & Options

### Models

| Model Code | Name | Base Price | Build Time (days) |
|------------|------|------------|-------------------|
| SEDAN_STD | Standard Sedan | 32,000 | 5 |
| SEDAN_LUX | Luxury Sedan | 48,000 | 7 |
| SUV_STD | Standard SUV | 42,000 | 6 |
| SUV_LUX | Luxury SUV | 62,000 | 8 |
| SPORT | Sports Coupe | 55,000 | 7 |
| TRUCK | Pickup Truck | 45,000 | 6 |

### Colors

| Code | Name | Type | Upcharge |
|------|------|------|----------|
| BLK | Obsidian Black | Standard | 0 |
| WHT | Pearl White | Standard | 0 |
| SLV | Metallic Silver | Standard | 0 |
| RED | Racing Red | Premium | 800 |
| BLU | Ocean Blue | Premium | 800 |
| GRN | Forest Green | Premium | 800 |
| GLD | Champagne Gold | Premium | 1,200 |

### Option Packages

| Code | Name | Price | Parts Added |
|------|------|-------|-------------|
| PERF | Performance Package | 5,500 | Sport suspension, brakes, exhaust |
| TECH | Technology Package | 3,200 | Nav system, premium audio, HUD |
| SAFE | Safety Package | 2,800 | Collision avoidance, lane assist, 360 camera |
| LEATH | Leather Interior | 2,400 | Leather seats, steering wheel, trim |
| PANO | Panoramic Roof | 1,800 | Glass roof panel, sunshade |
| TOW | Towing Package | 1,200 | Hitch, wiring, transmission cooler |

## Assembly Stations

```mermaid
flowchart LR
    S1[1. CHASSIS\nFrame Assembly] --> S2[2. POWER\nEngine/Motor]
    S2 --> S3[3. BODY\nBody Panels]
    S3 --> S4[4. PAINT\nPaint Shop]
    S4 --> S5[5. INTERIOR\nCabin Install]
    S5 --> S6[6. ELECTRIC\nWiring/Electronics]
    S6 --> S7[7. FINAL\nFinal Assembly]
    S7 --> S8[8. QC\nQuality Check]
    
    style S1 fill:#ffecb3
    style S8 fill:#c8e6c9
```

| Sequence | Code | Name | Cycle Time (min) | Parts Count |
|----------|------|------|------------------|-------------|
| 1 | CHASSIS | Frame Assembly | 45 | 12 |
| 2 | POWER | Powertrain Install | 60 | 18 |
| 3 | BODY | Body Panel Mount | 40 | 15 |
| 4 | PAINT | Paint Application | 90 | 3 |
| 5 | INTERIOR | Interior Installation | 55 | 25 |
| 6 | ELECTRIC | Electrical Systems | 50 | 20 |
| 7 | FINAL | Final Assembly | 35 | 10 |
| 8 | QC | Quality Control | 30 | 0 |

## Demo Mode Sequence

The demo runs through 16 steps, each with narration and Data Vault insight.

### Step Definitions

| Step | Scene | Duration (sec) | Narration | Data Vault Insight |
|------|-------|----------------|-----------|-------------------|
| 1 | Intro | 8 | "Welcome to AutoVault - watch Data Vault 2.0 in action as we build a car from order to delivery." | "Data Vault separates business keys (Hubs), relationships (Links), and descriptive data (Satellites) for maximum flexibility." |
| 2 | Customer Arrives | 6 | "Meet Sarah Chen. She's ready to configure her dream car." | "HUB_CUSTOMER stores her unique ID. SAT_CUSTOMER captures her details - and will track any changes over time." |
| 3 | Select Model | 6 | "Sarah chooses a Luxury SUV - perfect for her family adventures." | "The model selection is just data - it won't create records until she places the order." |
| 4 | Choose Color | 5 | "Ocean Blue catches her eye - a premium color with excellent resale value." | "Configuration choices will be stored as JSON in SAT_VEHICLE.options - flexible schema within structured vault." |
| 5 | Add Options | 6 | "Technology Package and Leather Interior complete her perfect build." | "Each option affects the Bill of Materials - more parts, more assembly steps, more satellite records." |
| 6 | Review Config | 5 | "Total price: $67,400. Estimated build time: 8 days." | "Pricing logic lives in the Information Mart - Raw Vault stores facts, marts calculate insights." |
| 7 | Place Order | 6 | "Order confirmed! VIN 1AV2B3C4D5E6F7G8H assigned." | "Three Hubs populated: HUB_ORDER, HUB_VEHICLE, HUB_CUSTOMER. LINK_ORDER connects them. Satellites capture initial state." |
| 8 | BOM Explosion | 7 | "The system identifies 87 parts needed across 8 assembly stations." | "LINK_BOM connects HUB_VEHICLE to each HUB_PART. This is Data Vault handling many-to-many relationships elegantly." |
| 9 | Build Starts | 5 | "Production begins! The chassis enters Station 1." | "LINK_ASSEMBLY created with vehicle + station + timestamp. SAT_LINK_ASSEMBLY will track duration and results." |
| 10 | Assembly Progress | 10 | "Watch the vehicle move through each station - chassis, powertrain, body, paint..." | "Each station completion creates a new LINK_ASSEMBLY record. Time-variant history preserved automatically." |
| 11 | Paint Shop | 6 | "Ocean Blue applied in the paint booth - 3 coats for that perfect finish." | "SAT_LINK_ASSEMBLY captures paint batch number, booth temp, cure time - full traceability." |
| 12 | Interior Install | 6 | "Leather seats, tech dashboard, premium audio - Sarah's options come to life." | "Option packages trigger specific LINK_BOM entries - the vault tracks exactly which parts went into her vehicle." |
| 13 | Quality Check | 6 | "Final inspection: 147-point checklist completed. Result: PASSED." | "SAT_LINK_ASSEMBLY for QC station stores all inspection results - audit trail forever preserved." |
| 14 | Ready to Ship | 5 | "Vehicle complete! Status updated to READY_FOR_DELIVERY." | "SAT_VEHICLE gets a new record with updated status. Old record preserved - we can query any point in time." |
| 15 | Delivery | 7 | "Shipped via AutoVault Express. Tracking: AVX-2025-88421." | "LINK_DELIVERY created. SAT_LINK_DELIVERY captures carrier, tracking, ship date." |
| 16 | Confirmed | 8 | "Sarah signs for her new SUV. Order complete!" | "SAT_LINK_DELIVERY updated with delivery timestamp and signature. The complete history lives in the vault forever." |

### Demo State Machine

```mermaid
stateDiagram-v2
    [*] --> Intro
    Intro --> CustomerArrives
    CustomerArrives --> SelectModel
    SelectModel --> ChooseColor
    ChooseColor --> AddOptions
    AddOptions --> ReviewConfig
    ReviewConfig --> PlaceOrder
    PlaceOrder --> BOMExplosion
    BOMExplosion --> BuildStarts
    BuildStarts --> AssemblyProgress
    AssemblyProgress --> PaintShop
    PaintShop --> InteriorInstall
    InteriorInstall --> QualityCheck
    QualityCheck --> ReadyToShip
    ReadyToShip --> Delivery
    Delivery --> Confirmed
    Confirmed --> [*]
    
    Confirmed --> Intro: Loop Mode
```

## UI Layout

### Main Screen Structure

```mermaid
flowchart TB
    subgraph Header["Header Bar"]
        Logo[AutoVault Logo]
        ModeToggle[Demo / Production Toggle]
        Settings[Settings]
    end
    
    subgraph MainArea["Main Content Area"]
        subgraph LeftPanel["Visualization Panel (65%)"]
            Viz[Dynamic Content:\n- Car Configurator\n- Assembly Animation\n- Progress Tracking\n- Data Flow Diagram]
        end
        subgraph RightPanel["Narrator Panel (35%)"]
            Story[Story Text]
            Insight[Data Vault Insight]
            DataCounts[Live Record Counts]
        end
    end
    
    subgraph Controls["Playback Controls (Demo Mode)"]
        Prev[Previous]
        PlayPause[Play/Pause]
        Next[Next]
        Progress[Progress Bar]
        Speed[Speed Control]
    end
    
    subgraph Footer["Status Bar"]
        Step[Current Step]
        Mode[Runtime Mode]
        DBStatus[Snowflake Status]
    end
    
    Header --> MainArea
    MainArea --> Controls
    Controls --> Footer
```

### Tab Structure (Production Mode)

```mermaid
flowchart LR
    subgraph Tabs
        T1[🚗 Configure]
        T2[📋 My Orders]
        T3[�icing: Production]
        T4[📊 Analytics]
    end
    
    T1 --> C1[Model Selection\nColor Picker\nOptions Checklist\nPrice Calculator]
    T2 --> C2[Order History\nBuild Progress\nDelivery Tracking]
    T3 --> C3[Assembly Queue\nStation Status\nParts Inventory]
    T4 --> C4[Data Vault Explorer\nRecord Counts\nTimeline View]
```

## Directory Structure

```
autovault/
├── README.md
├── requirements.txt
├── pyproject.toml
├── .env.example
├── .gitignore
│
├── app/
│   ├── __init__.py
│   ├── main.py                     # Streamlit entry point
│   ├── config.py                   # App configuration
│   │
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── components/
│   │   │   ├── __init__.py
│   │   │   ├── header.py           # Logo, mode toggle
│   │   │   ├── narrator.py         # Story + insight panels
│   │   │   ├── playback.py         # Demo controls
│   │   │   ├── car_configurator.py # Vehicle config UI
│   │   │   ├── assembly_view.py    # Production progress
│   │   │   ├── data_vault_viz.py   # DV diagram visualization
│   │   │   └── metrics.py          # Record counters
│   │   │
│   │   ├── pages/
│   │   │   ├── __init__.py
│   │   │   ├── demo.py             # Demo mode page
│   │   │   ├── configure.py        # Production: configurator
│   │   │   ├── orders.py           # Production: order tracking
│   │   │   ├── production.py       # Production: factory view
│   │   │   └── analytics.py        # Data exploration
│   │   │
│   │   └── styles/
│   │       └── custom.css
│   │
│   ├── demo/
│   │   ├── __init__.py
│   │   ├── engine.py               # Demo state machine
│   │   ├── steps.py                # Step definitions
│   │   ├── narrator.py             # Narration content
│   │   └── animations.py           # Visual transitions
│   │
│   ├── simulation/
│   │   ├── __init__.py
│   │   ├── generator.py            # Data generation
│   │   ├── customer.py             # Customer simulation
│   │   ├── vehicle.py              # Vehicle/config logic
│   │   ├── assembly.py             # Build simulation
│   │   └── delivery.py             # Delivery simulation
│   │
│   └── data/
│       ├── __init__.py
│       ├── models.py               # Pydantic models
│       ├── reference/
│       │   ├── models.json         # Vehicle models
│       │   ├── colors.json         # Color options
│       │   ├── options.json        # Option packages
│       │   ├── parts.json          # Parts catalog
│       │   ├── stations.json       # Assembly stations
│       │   └── suppliers.json      # Supplier data
│       └── sample/
│           └── demo_customer.json  # Demo mode customer
│
├── snowflake/
│   ├── README.md
│   ├── setup/
│   │   ├── 00_database.sql         # Database, schemas, warehouses
│   │   ├── 01_raw_vault.sql        # Hubs, Links, Satellites
│   │   ├── 02_business_vault.sql   # PITs, Bridges
│   │   ├── 03_information_marts.sql # Mart tables/views
│   │   ├── 04_streams.sql          # CDC streams
│   │   ├── 05_tasks.sql            # Scheduled tasks
│   │   ├── 06_dynamic_tables.sql   # Auto-refreshing marts
│   │   └── 07_seed_data.sql        # Reference data
│   │
│   ├── stored_procedures/
│   │   ├── sp_load_customer.sql
│   │   ├── sp_load_vehicle.sql
│   │   ├── sp_load_order.sql
│   │   ├── sp_load_assembly.sql
│   │   └── sp_load_delivery.sql
│   │
│   └── queries/
│       ├── customer_360.sql        # Customer view query
│       ├── vehicle_history.sql     # Point-in-time query
│       ├── production_status.sql   # Factory dashboard
│       └── parts_consumption.sql   # Inventory query
│
├── tests/
│   ├── __init__.py
│   ├── test_simulation.py
│   ├── test_demo_engine.py
│   └── test_data_models.py
│
└── scripts/
    ├── setup_snowflake.py          # Run all SQL setup
    ├── reset_demo.py               # Clear and reset for demo
    └── generate_sample_data.py     # Bulk data generation
```

## Snowflake Objects

### Databases and Schemas

| Database | Schema | Purpose |
|----------|--------|---------|
| AUTOVAULT | RAW_VAULT | Hubs, Links, Satellites |
| AUTOVAULT | BUSINESS_VAULT | PITs, Bridges, calculated tables |
| AUTOVAULT | MARTS | Information Marts for reporting |
| AUTOVAULT | STAGING | Landing zone for incoming data |
| AUTOVAULT | REFERENCE | Static reference data |

### Hub Tables

All hubs follow this pattern:

| Column | Type | Description |
|--------|------|-------------|
| {entity}_HK | VARCHAR(32) | Hash key (MD5 of business key) |
| {entity}_BK | VARCHAR | Business key |
| LOAD_DTS | TIMESTAMP_NTZ | Load timestamp |
| RECORD_SOURCE | VARCHAR | Source system identifier |

### Satellite Tables

All satellites follow this pattern:

| Column | Type | Description |
|--------|------|-------------|
| {entity}_HK | VARCHAR(32) | Parent hub/link hash key |
| LOAD_DTS | TIMESTAMP_NTZ | Load timestamp (part of PK) |
| LOAD_END_DTS | TIMESTAMP_NTZ | End timestamp (NULL if current) |
| RECORD_SOURCE | VARCHAR | Source system identifier |
| HASH_DIFF | VARCHAR(32) | Hash of attribute values |
| ... | ... | Entity-specific attributes |

### Streams and Tasks

| Stream | Source | Purpose |
|--------|--------|---------|
| STM_SAT_ORDER | SAT_ORDER | Detect order status changes |
| STM_SAT_VEHICLE | SAT_VEHICLE | Detect vehicle status changes |
| STM_LINK_ASSEMBLY | LINK_ASSEMBLY | Detect new assembly events |

| Task | Schedule | Action |
|------|----------|--------|
| TSK_REFRESH_CUSTOMER_MART | 1 minute | Update customer 360 mart |
| TSK_REFRESH_PRODUCTION_MART | 1 minute | Update production dashboard |
| TSK_CHECK_DELIVERY | 5 minutes | Process delivery confirmations |

## Environment Variables

```
# Snowflake Connection
SNOWFLAKE_ACCOUNT=your_account
SNOWFLAKE_USER=your_user
SNOWFLAKE_PASSWORD=your_password
SNOWFLAKE_WAREHOUSE=AUTOVAULT_WH
SNOWFLAKE_DATABASE=AUTOVAULT
SNOWFLAKE_ROLE=AUTOVAULT_ROLE

# App Configuration
AUTOVAULT_MODE=demo|production
DEMO_SPEED=1.0
DEMO_AUTO_LOOP=false

# Optional: Cortex AI
ENABLE_CORTEX=false
```

## Running the Application

### Demo Mode

```bash
# Start in demo mode
streamlit run app/main.py -- --mode demo

# Auto-play with looping
streamlit run app/main.py -- --mode demo --auto-play --loop
```

### Production Mode

```bash
# Start in production mode
streamlit run app/main.py -- --mode production
```

### Setup Snowflake

```bash
# Run all setup scripts
python scripts/setup_snowflake.py

# Reset for fresh demo
python scripts/reset_demo.py
```

## Key Interactions

### Placing an Order (Production Mode)

```mermaid
sequenceDiagram
    participant U as User
    participant UI as Streamlit
    participant Sim as Simulation
    participant SF as Snowflake
    
    U->>UI: Configure vehicle
    U->>UI: Click "Place Order"
    UI->>Sim: generate_order(config)
    Sim->>Sim: Generate VIN
    Sim->>Sim: Calculate BOM
    Sim->>SF: INSERT HUB_CUSTOMER
    Sim->>SF: INSERT HUB_VEHICLE
    Sim->>SF: INSERT HUB_ORDER
    Sim->>SF: INSERT LINK_ORDER
    Sim->>SF: INSERT SAT_* records
    Sim->>SF: INSERT LINK_BOM records
    SF-->>Sim: Commit
    Sim-->>UI: Order confirmation
    UI-->>U: Display VIN + ETA
```

### Assembly Progression

```mermaid
sequenceDiagram
    participant Task as Scheduled Task
    participant SF as Snowflake
    participant Stream as DDB Stream
    participant Mart as Information Mart
    
    Task->>SF: Check pending vehicles
    SF-->>Task: Vehicle list
    loop Each Station
        Task->>SF: INSERT LINK_ASSEMBLY
        Task->>SF: INSERT SAT_LINK_ASSEMBLY
        Task->>SF: UPDATE SAT_VEHICLE (status)
        SF->>Stream: CDC event
        Stream->>Mart: Trigger refresh
    end
    Task->>SF: Final QC complete
    Task->>SF: UPDATE SAT_VEHICLE (READY)
```

## Demo Mode Controls

| Control | Key | Action |
|---------|-----|--------|
| Play/Pause | Space | Toggle auto-advance |
| Next Step | → | Advance one step |
| Previous | ← | Go back one step |
| Speed Up | + | Increase speed |
| Slow Down | - | Decrease speed |
| Restart | R | Return to step 1 |
| Jump | 1-9 | Jump to step N |

## Visual Components

### Car Configurator

Display vehicle with selected options:
- Model silhouette image
- Color applied as overlay/tint
- Option badges displayed
- Real-time price update

### Assembly Progress

- Horizontal station pipeline
- Current station highlighted
- Completed stations checked
- Time elapsed per station
- Overall progress percentage

### Data Vault Visualization

- Interactive ER diagram
- Nodes light up when data inserted
- Record counts per table
- Recent records preview
- Hash key display (educational)

### Narrator Panel

- Story text (large, readable)
- Data Vault insight (smaller, technical)
- Typewriter effect for text
- Icon indicators (📖 story, 🔍 insight)

## Success Criteria

### Demo Mode
- [ ] Runs through all 16 steps without manual intervention
- [ ] Narration syncs with visuals
- [ ] Data actually inserted into Snowflake
- [ ] Record counts update in real-time
- [ ] Playback controls work (pause, speed, skip)
- [ ] Can loop continuously

### Production Mode
- [ ] Customer can configure any valid combination
- [ ] Order placement creates all required records
- [ ] Build progress visible in real-time
- [ ] Delivery confirmation updates correctly
- [ ] Data Vault integrity maintained

### Data Vault
- [ ] All hubs use hash keys correctly
- [ ] Satellites track history (no updates, only inserts)
- [ ] Links properly connect entities
- [ ] Point-in-time queries return correct state
- [ ] Streams and tasks function properly

## Future Enhancements (Out of Scope)

- Audio narration with voice synthesis
- Multiple simultaneous builds
- Supplier delay simulation
- Quality failure scenarios
- Cortex AI predictions
- Multi-language support
- Mobile-responsive layout
