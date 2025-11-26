# AutoVault Documentation

AutoVault is a self-demonstrating Streamlit application showcasing Data Vault 2.0 methodology through a car manufacturing scenario.

## Documentation Contents

- [Architecture](./architecture.md) - System architecture and design
- [Data Vault Model](./data-vault-model.md) - Complete Data Vault 2.0 schema
- [Demo Mode Guide](./demo-guide.md) - Guide to the 16-step demo
- [API Reference](./api-reference.md) - Internal API documentation
- [Snowflake Setup](./snowflake-setup.md) - Database setup guide

## Quick Links

```mermaid
flowchart LR
    subgraph Documentation
        A[Architecture] --> B[Data Vault Model]
        B --> C[Demo Guide]
        C --> D[API Reference]
        D --> E[Snowflake Setup]
    end
```

## Getting Started

```bash
# Install dependencies
pip install -r requirements.txt

# Run in demo mode
streamlit run app/main.py -- --mode demo

# Run in production mode
streamlit run app/main.py -- --mode production
```
