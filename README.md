# AutoVault - Data Vault 2.0 in Motion

A self-demonstrating Streamlit application showcasing Data Vault 2.0 methodology through a car manufacturing scenario.

## Overview

AutoVault tells the story of a customer configuring, ordering, and receiving a custom-built vehicle. The application demonstrates Data Vault 2.0 concepts in real-time:

- **Demo Mode**: 16-step narrated walkthrough teaching Data Vault 2.0 concepts
- **Production Mode**: Interactive vehicle configurator with order tracking

```mermaid
flowchart LR
    A[Customer<br/>Configures] --> B[Order<br/>Placed]
    B --> C[VIN<br/>Assigned]
    C --> D[Build<br/>Starts]
    D --> E[Assembly<br/>Stages]
    E --> F[Quality<br/>Check]
    F --> G[Ship]
    G --> H[Delivery<br/>Confirmed]

    style A fill:#e1f5fe
    style H fill:#c8e6c9
```

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run in demo mode
streamlit run app/main.py -- --mode demo

# Run in production mode
streamlit run app/main.py -- --mode production
```

## Features

### Demo Mode
- 16-step narrated walkthrough
- Auto-advancing with play/pause controls
- Real-time Data Vault record counting
- Educational insights at each step

### Production Mode
- Vehicle configurator with real-time pricing
- Order tracking with assembly progress
- Factory floor dashboard
- Data Vault analytics explorer

## Data Vault Model

```mermaid
erDiagram
    HUB_CUSTOMER ||--o{ LINK_ORDER : places
    HUB_VEHICLE ||--o{ LINK_ORDER : contains
    HUB_ORDER ||--o{ LINK_ORDER : is
    HUB_VEHICLE ||--o{ LINK_BOM : requires
    HUB_PART ||--o{ LINK_BOM : used_in
    HUB_VEHICLE ||--o{ LINK_ASSEMBLY : built_at
    HUB_STATION ||--o{ LINK_ASSEMBLY : processes
    HUB_VEHICLE ||--o{ LINK_DELIVERY : delivered
    HUB_CUSTOMER ||--o{ LINK_DELIVERY : receives
```

### Key Tables

| Type | Tables |
|------|--------|
| Hubs | CUSTOMER, VEHICLE, ORDER, PART, SUPPLIER, STATION |
| Links | ORDER, BOM, PART_SUPPLIER, ASSEMBLY, DELIVERY |
| Satellites | CUSTOMER, VEHICLE, ORDER, PART, ASSEMBLY, DELIVERY |

## Assembly Pipeline

```mermaid
flowchart LR
    S1[CHASSIS] --> S2[POWER]
    S2 --> S3[BODY]
    S3 --> S4[PAINT]
    S4 --> S5[INTERIOR]
    S5 --> S6[ELECTRIC]
    S6 --> S7[FINAL]
    S7 --> S8[QC]

    style S1 fill:#ffecb3
    style S8 fill:#c8e6c9
```

## Project Structure

```
autovault/
├── app/
│   ├── main.py              # Streamlit entry point
│   ├── config.py            # Configuration constants
│   ├── ui/                  # UI components and pages
│   ├── demo/                # Demo engine
│   ├── simulation/          # Data simulation
│   └── data/                # Pydantic models
├── snowflake/               # DDL and queries
├── docs/                    # Documentation
├── scripts/                 # Setup scripts
└── tests/                   # Test suite
```

## Configuration

### Vehicle Models

| Model | Base Price | Build Time |
|-------|-----------|------------|
| Standard Sedan | $32,000 | 5 days |
| Luxury Sedan | $48,000 | 7 days |
| Standard SUV | $42,000 | 6 days |
| Luxury SUV | $62,000 | 8 days |
| Sports Coupe | $55,000 | 7 days |
| Pickup Truck | $45,000 | 6 days |

### Colors

- Standard: Obsidian Black, Pearl White, Metallic Silver
- Premium (+$800): Racing Red, Ocean Blue, Forest Green
- Premium (+$1,200): Champagne Gold

### Option Packages

| Package | Price |
|---------|-------|
| Performance | $5,500 |
| Technology | $3,200 |
| Safety | $2,800 |
| Leather Interior | $2,400 |
| Panoramic Roof | $1,800 |
| Towing | $1,200 |

## Snowflake Setup (Optional)

The app runs without Snowflake using in-memory simulation. For production:

```bash
# Set environment variables
export SNOWFLAKE_ACCOUNT=your_account
export SNOWFLAKE_USER=your_user
export SNOWFLAKE_PASSWORD=your_password

# Run setup
python scripts/setup_snowflake.py
```

## Documentation

- [Architecture](docs/architecture.md) - System design
- [Data Vault Model](docs/data-vault-model.md) - Complete schema
- [Demo Guide](docs/demo-guide.md) - 16-step walkthrough
- [API Reference](docs/api-reference.md) - Code documentation
- [Snowflake Setup](docs/snowflake-setup.md) - Database setup

## License

MIT License
