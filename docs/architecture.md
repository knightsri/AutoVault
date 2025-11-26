# AutoVault Architecture

## Overview

AutoVault demonstrates Data Vault 2.0 methodology through an interactive car manufacturing simulation. The application runs in two modes:

- **Demo Mode**: Self-running 16-step narrated walkthrough
- **Production Mode**: Interactive vehicle configurator and order management

## System Architecture

```mermaid
flowchart TB
    subgraph Frontend["Streamlit Frontend"]
        UI[UI Layer]
        Demo[Demo Engine]
        Sim[Simulation Engine]
    end

    subgraph Backend["Data Layer"]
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
    end

    subgraph Snowflake["Snowflake (Optional)"]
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

## Component Architecture

```mermaid
flowchart LR
    subgraph App["app/"]
        Main[main.py]
        Config[config.py]

        subgraph UI["ui/"]
            Components[components/]
            Pages[pages/]
            Styles[styles/]
        end

        subgraph DemoMod["demo/"]
            Engine[engine.py]
            Steps[steps.py]
        end

        subgraph SimMod["simulation/"]
            Generator[generator.py]
            Customer[customer.py]
            Vehicle[vehicle.py]
            Assembly[assembly.py]
            Delivery[delivery.py]
        end

        subgraph Data["data/"]
            Models[models.py]
        end
    end

    Main --> Config
    Main --> UI
    Main --> DemoMod
    DemoMod --> SimMod
    SimMod --> Data
```

## Directory Structure

```
autovault/
├── app/
│   ├── main.py                 # Streamlit entry point
│   ├── config.py               # Configuration constants
│   ├── ui/
│   │   ├── components/         # Reusable UI components
│   │   │   ├── header.py
│   │   │   ├── narrator.py
│   │   │   ├── playback.py
│   │   │   ├── car_configurator.py
│   │   │   ├── assembly_view.py
│   │   │   ├── data_vault_viz.py
│   │   │   └── metrics.py
│   │   ├── pages/              # Application pages
│   │   │   ├── demo.py
│   │   │   ├── configure.py
│   │   │   ├── orders.py
│   │   │   ├── production.py
│   │   │   └── analytics.py
│   │   └── styles/
│   │       └── custom.css
│   ├── demo/
│   │   ├── engine.py           # Demo state machine
│   │   └── steps.py            # 16 step definitions
│   ├── simulation/
│   │   ├── generator.py        # Data generation
│   │   ├── customer.py
│   │   ├── vehicle.py
│   │   ├── assembly.py
│   │   └── delivery.py
│   └── data/
│       └── models.py           # Pydantic models
├── snowflake/
│   ├── setup/                  # DDL scripts
│   ├── stored_procedures/
│   └── queries/
├── tests/
├── scripts/
└── docs/
```

## Data Flow

```mermaid
sequenceDiagram
    participant U as User
    participant UI as Streamlit UI
    participant Sim as Simulation Engine
    participant DV as Data Vault (Mock)

    U->>UI: Configure Vehicle
    UI->>Sim: Generate Config
    U->>UI: Place Order
    UI->>Sim: Create Order
    Sim->>DV: Insert HUB_CUSTOMER
    Sim->>DV: Insert HUB_VEHICLE
    Sim->>DV: Insert HUB_ORDER
    Sim->>DV: Insert LINK_ORDER
    Sim->>DV: Insert SAT_* Records
    Sim->>DV: Insert LINK_BOM (87 parts)

    loop Assembly Stations
        Sim->>DV: Insert LINK_ASSEMBLY
        Sim->>DV: Insert SAT_LINK_ASSEMBLY
        Sim->>DV: Update SAT_VEHICLE (status)
    end

    Sim->>DV: Insert LINK_DELIVERY
    Sim->>DV: Insert SAT_LINK_DELIVERY
    DV-->>UI: Record Counts Update
    UI-->>U: Display Progress
```

## Session State Management

AutoVault uses Streamlit's `st.session_state` for persistence:

```mermaid
stateDiagram-v2
    [*] --> Init: App Start

    state Init {
        [*] --> SetMode
        SetMode --> InitDemo: Demo Mode
        SetMode --> InitProd: Production Mode
    }

    state Demo {
        InitDemo --> Playing
        Playing --> Paused: Pause
        Paused --> Playing: Play
        Playing --> NextStep: Timer
        NextStep --> Playing
        NextStep --> Complete: Step 16
        Complete --> Playing: Loop
    }

    state Production {
        InitProd --> Configuring
        Configuring --> Ordering
        Ordering --> Tracking
        Tracking --> Analytics
    }
```

## Technology Stack

| Component | Technology |
|-----------|------------|
| Frontend | Streamlit |
| Data Models | Pydantic |
| Database | Snowflake (optional) |
| State | Streamlit Session State |
| Visualization | Streamlit + HTML/CSS |

## Key Design Decisions

1. **In-Memory Simulation**: No Snowflake required for demo mode
2. **Session State Persistence**: All data stored in Streamlit session
3. **Component-Based UI**: Reusable components for consistency
4. **16-Step Demo**: Complete order-to-delivery walkthrough
5. **Real-Time Metrics**: Live Data Vault record counts
