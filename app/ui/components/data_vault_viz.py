"""Data Vault visualization component for AutoVault"""
import streamlit as st
from typing import Dict, List, Any


def render_data_vault_viz(
    record_counts: Dict[str, int],
    highlighted_tables: List[str] = None
):
    """
    Render a visual representation of the Data Vault schema

    Args:
        record_counts: Dict of table name -> record count
        highlighted_tables: Tables to highlight (recently updated)
    """
    if highlighted_tables is None:
        highlighted_tables = []

    st.markdown("### 🗄️ Data Vault Schema")

    # Hub tables
    st.markdown("#### Hubs (Business Keys)")
    hub_cols = st.columns(6)
    hubs = ["HUB_CUSTOMER", "HUB_VEHICLE", "HUB_ORDER", "HUB_PART", "HUB_SUPPLIER", "HUB_STATION"]

    for idx, hub in enumerate(hubs):
        with hub_cols[idx]:
            count = record_counts.get(hub, 0)
            is_highlighted = hub in highlighted_tables
            _render_table_box(hub.replace("HUB_", ""), count, "hub", is_highlighted)

    # Link tables
    st.markdown("#### Links (Relationships)")
    link_cols = st.columns(5)
    links = ["LINK_ORDER", "LINK_BOM", "LINK_PART_SUPPLIER", "LINK_ASSEMBLY", "LINK_DELIVERY"]

    for idx, link in enumerate(links):
        with link_cols[idx]:
            count = record_counts.get(link, 0)
            is_highlighted = link in highlighted_tables
            _render_table_box(link.replace("LINK_", ""), count, "link", is_highlighted)

    # Satellite tables
    st.markdown("#### Satellites (Attributes)")
    sat_cols = st.columns(4)
    satellites = [
        ["SAT_CUSTOMER", "SAT_VEHICLE", "SAT_ORDER", "SAT_PART"],
        ["SAT_SUPPLIER", "SAT_STATION", "SAT_LINK_ASSEMBLY", "SAT_LINK_DELIVERY"]
    ]

    for row in satellites:
        sat_cols = st.columns(4)
        for idx, sat in enumerate(row):
            with sat_cols[idx]:
                count = record_counts.get(sat, 0)
                is_highlighted = sat in highlighted_tables
                name = sat.replace("SAT_LINK_", "L_").replace("SAT_", "")
                _render_table_box(name, count, "satellite", is_highlighted)


def _render_table_box(name: str, count: int, table_type: str, highlighted: bool = False):
    """Render a single table box"""
    colors = {
        "hub": {"bg": "#E3F2FD", "border": "#1E88E5", "text": "#1565C0"},
        "link": {"bg": "#F3E5F5", "border": "#8E24AA", "text": "#6A1B9A"},
        "satellite": {"bg": "#FFF8E1", "border": "#FFA000", "text": "#E65100"}
    }

    style = colors.get(table_type, colors["hub"])
    border_width = "3px" if highlighted else "1px"
    animation = "box-shadow: 0 0 10px rgba(30, 136, 229, 0.5);" if highlighted else ""

    st.markdown(f"""
    <div style="
        background: {style['bg']};
        border: {border_width} solid {style['border']};
        border-radius: 8px;
        padding: 8px;
        text-align: center;
        margin: 3px 0;
        {animation}
    ">
        <div style="
            font-size: 0.75em;
            font-weight: bold;
            color: {style['text']};
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        ">{name}</div>
        <div style="
            font-size: 1.2em;
            font-weight: bold;
            color: #333;
        ">{count:,}</div>
    </div>
    """, unsafe_allow_html=True)


def render_record_counts_summary(record_counts: Dict[str, int]):
    """Render a summary of record counts by type"""
    hubs = sum(v for k, v in record_counts.items() if k.startswith("HUB_"))
    links = sum(v for k, v in record_counts.items() if k.startswith("LINK_"))
    sats = sum(v for k, v in record_counts.items() if k.startswith("SAT_"))
    total = hubs + links + sats

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Hubs", f"{hubs:,}", help="Business key tables")
    with col2:
        st.metric("Links", f"{links:,}", help="Relationship tables")
    with col3:
        st.metric("Satellites", f"{sats:,}", help="Attribute tables")
    with col4:
        st.metric("Total Records", f"{total:,}")


def render_schema_diagram():
    """Render the Data Vault schema as a diagram using Mermaid"""
    st.markdown("""
    ```mermaid
    erDiagram
        HUB_CUSTOMER ||--o{ LINK_ORDER : places
        HUB_VEHICLE ||--o{ LINK_ORDER : contains
        HUB_ORDER ||--o{ LINK_ORDER : is
        HUB_VEHICLE ||--o{ LINK_BOM : requires
        HUB_PART ||--o{ LINK_BOM : used_in
        HUB_PART ||--o{ LINK_PART_SUPPLIER : supplied_by
        HUB_SUPPLIER ||--o{ LINK_PART_SUPPLIER : supplies
        HUB_VEHICLE ||--o{ LINK_ASSEMBLY : built_at
        HUB_STATION ||--o{ LINK_ASSEMBLY : processes
        HUB_VEHICLE ||--o{ LINK_DELIVERY : delivered
        HUB_CUSTOMER ||--o{ LINK_DELIVERY : receives

        HUB_CUSTOMER ||--|| SAT_CUSTOMER : has
        HUB_VEHICLE ||--|| SAT_VEHICLE : has
        HUB_ORDER ||--|| SAT_ORDER : has
        LINK_ASSEMBLY ||--|| SAT_LINK_ASSEMBLY : has
        LINK_DELIVERY ||--|| SAT_LINK_DELIVERY : has
    ```
    """)


def render_vault_table_detail(table_name: str, record_counts: Dict[str, int]):
    """Render details for a specific vault table"""
    count = record_counts.get(table_name, 0)

    table_info = {
        "HUB_CUSTOMER": {"desc": "Stores unique customer identifiers", "key": "customer_id"},
        "HUB_VEHICLE": {"desc": "Stores Vehicle Identification Numbers", "key": "VIN"},
        "HUB_ORDER": {"desc": "Stores order reference numbers", "key": "order_number"},
        "HUB_PART": {"desc": "Stores part/component identifiers", "key": "part_number"},
        "HUB_SUPPLIER": {"desc": "Stores supplier identifiers", "key": "supplier_id"},
        "HUB_STATION": {"desc": "Stores assembly station codes", "key": "station_code"},
        "LINK_ORDER": {"desc": "Connects Customer, Vehicle, and Order", "key": "order_lk"},
        "LINK_BOM": {"desc": "Bill of Materials - Vehicle to Parts", "key": "bom_lk"},
        "LINK_ASSEMBLY": {"desc": "Vehicle assembly at Station", "key": "assembly_lk"},
        "LINK_DELIVERY": {"desc": "Vehicle delivery to Customer", "key": "delivery_lk"},
    }

    info = table_info.get(table_name, {"desc": "Data Vault table", "key": "hash_key"})

    st.markdown(f"""
    <div style="
        background: #f5f5f5;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #1E88E5;
    ">
        <h4 style="margin: 0 0 10px 0;">{table_name}</h4>
        <p style="margin: 0 0 5px 0; color: #666;">{info['desc']}</p>
        <p style="margin: 0; font-size: 0.9em;">
            <strong>Business Key:</strong> {info['key']}
            <strong style="margin-left: 20px;">Records:</strong> {count:,}
        </p>
    </div>
    """, unsafe_allow_html=True)
