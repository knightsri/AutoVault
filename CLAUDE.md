# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

AutoVault is a **Python Streamlit application** demonstrating Data Vault 2.0 methodology through a car manufacturing scenario. It runs in two modes:

- **Demo Mode**: Self-running 16-step narrated walkthrough teaching Data Vault 2.0 concepts
- **Production Mode**: Interactive vehicle configurator with order tracking and analytics

The project is defined by a comprehensive specification (`autovault-spec.md`) designed for autonomous implementation.

## Commands

```bash
# Demo mode
streamlit run app/main.py -- --mode demo

# Demo mode with auto-play and looping
streamlit run app/main.py -- --mode demo --auto-play --loop

# Production mode
streamlit run app/main.py -- --mode production

# Setup Snowflake (optional - app can run without real Snowflake)
python scripts/setup_snowflake.py

# Reset for fresh demo
python scripts/reset_demo.py
```

## Architecture

### Technology Stack
- **Frontend**: Streamlit
- **Database**: Snowflake (mocked for demo - app must run without real connection)
- **Data Models**: Pydantic
- **Data Architecture**: Data Vault 2.0 (Hubs, Links, Satellites)

### Directory Structure
```
app/
├── main.py              # Streamlit entry point
├── config.py            # All constants (models, colors, options, stations)
├── ui/
│   ├── components/      # Reusable UI components
│   └── pages/           # Demo and production mode pages
├── demo/
│   ├── engine.py        # Demo state machine and step execution
│   └── steps.py         # 16 step definitions with narration
└── simulation/          # Data generation and business logic

snowflake/
├── setup/               # DDL for database, schemas, Raw Vault tables
├── stored_procedures/   # Data loading procedures
└── queries/             # Mart queries
```

### Data Vault Model

**Hubs (Business Keys):**
- HUB_CUSTOMER (customer_id), HUB_VEHICLE (VIN), HUB_ORDER (order_number)
- HUB_PART (part_number), HUB_SUPPLIER (supplier_id), HUB_STATION (station_code)

**Links (Relationships):**
- LINK_ORDER (customer-vehicle-order)
- LINK_BOM (vehicle-part bill of materials)
- LINK_PART_SUPPLIER, LINK_ASSEMBLY, LINK_DELIVERY

**Satellites (Time-variant attributes):**
- SAT_CUSTOMER, SAT_VEHICLE, SAT_ORDER, SAT_PART, SAT_SUPPLIER, SAT_STATION
- SAT_LINK_ASSEMBLY, SAT_LINK_DELIVERY

### Assembly Pipeline
8 stations in sequence: CHASSIS → POWER → BODY → PAINT → INTERIOR → ELECTRIC → FINAL → QC

## Build Order

Execute implementation in this exact sequence:

1. **Project Setup**: Directory structure, requirements.txt, .env.example, __init__.py files
2. **Configuration Layer**: app/config.py with all constants as Python dicts
3. **Snowflake DDL**: Database, schemas, Hubs, Links, Satellites, seed data
4. **Demo Engine**: 16 steps with narration and DV insights, timer-based auto-advance
5. **Production UI**: Configure, Orders, Production, Analytics pages
6. **Main Application**: Entry point with mode toggle and routing

## Implementation Guidelines

- **No external API calls** - Simulate Snowflake interactions in-memory for demo
- **Session state for persistence** - Use `st.session_state` for all runtime data
- **Self-contained visualizations** - Use Streamlit native components + HTML/CSS
- **Demo mode must auto-advance** - Timer-based step progression with play/pause
- **Record counters must update** - Show Data Vault table counts incrementing

### Decision Rules

| Scenario | Solution |
|----------|----------|
| Missing detail | Use reasonable defaults from spec context |
| Multiple approaches | Choose simplest that meets requirements |
| Snowflake connection | Mock it - app must run without real Snowflake |
| Complex visualization | Use Streamlit columns + markdown + HTML |
| Animation needs | Use `st.empty()` + `time.sleep()` pattern |
| Unclear UI layout | Follow the UI Layout Mermaid diagram in spec |

## Validation Checklist

- `streamlit run app/main.py` launches without errors
- Demo mode cycles through all 16 steps
- Play/Pause/Next/Previous controls work
- Record counters increment during demo
- Production mode shows all 4 tabs (Configure, Orders, Production, Analytics)
- Vehicle configurator calculates price correctly
- Assembly progress bar renders with 8 stations

## Reference Data

**Vehicle Models**: SEDAN_STD ($32k), SEDAN_LUX ($48k), SUV_STD ($42k), SUV_LUX ($62k), SPORT ($55k), TRUCK ($45k)

**Colors**: BLK, WHT, SLV (standard), RED, BLU, GRN (+$800), GLD (+$1200)

**Options**: PERF ($5500), TECH ($3200), SAFE ($2800), LEATH ($2400), PANO ($1800), TOW ($1200)
