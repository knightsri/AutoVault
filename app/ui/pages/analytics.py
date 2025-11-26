"""Analytics and Data Vault explorer page"""
import streamlit as st
import pandas as pd
from datetime import datetime

from app.config import STATIONS, VEHICLE_MODELS, COLORS, OPTIONS
from app.ui.components.data_vault_viz import render_data_vault_viz, render_schema_diagram
from app.ui.components.metrics import render_metrics, render_detailed_metrics


def render_analytics_page():
    """Render the analytics and Data Vault explorer page"""
    st.markdown("## 📊 Data Vault Analytics")

    # Tabs for different views
    tab1, tab2, tab3, tab4 = st.tabs([
        "📈 Overview",
        "🗄️ Schema Explorer",
        "📋 Audit Trail",
        "🔍 Query Builder"
    ])

    with tab1:
        render_overview_tab()

    with tab2:
        render_schema_tab()

    with tab3:
        render_audit_tab()

    with tab4:
        render_query_tab()


def render_overview_tab():
    """Render the overview analytics tab"""
    st.markdown("### Data Vault Overview")

    # Calculate metrics from orders
    orders = st.session_state.get("prod_orders", [])

    # Simulated record counts based on orders
    record_counts = calculate_record_counts(orders)

    render_metrics(record_counts, show_all=True)

    st.markdown("---")

    # Order statistics
    st.markdown("### Order Statistics")

    if orders:
        col1, col2, col3 = st.columns(3)

        total_revenue = sum(o["order"].total_price for o in orders)
        avg_order = total_revenue / len(orders) if orders else 0

        with col1:
            st.metric("Total Orders", len(orders))
        with col2:
            st.metric("Total Revenue", f"${total_revenue:,.0f}")
        with col3:
            st.metric("Avg Order Value", f"${avg_order:,.0f}")

        # Model distribution
        st.markdown("### Model Distribution")
        model_counts = {}
        for o in orders:
            model = o["vehicle"].model_name
            model_counts[model] = model_counts.get(model, 0) + 1

        if model_counts:
            df = pd.DataFrame(
                list(model_counts.items()),
                columns=["Model", "Count"]
            )
            st.bar_chart(df.set_index("Model"))

        # Status distribution
        st.markdown("### Order Status Distribution")
        status_counts = {}
        for o in orders:
            status = o["order"].status
            status_counts[status] = status_counts.get(status, 0) + 1

        for status, count in status_counts.items():
            pct = (count / len(orders)) * 100
            st.markdown(f"**{status}:** {count} ({pct:.1f}%)")
            st.progress(pct / 100)

    else:
        st.info("No order data yet. Place some orders to see analytics.")


def render_schema_tab():
    """Render the schema explorer tab"""
    st.markdown("### Data Vault Schema")

    st.markdown("""
    The Data Vault 2.0 model consists of three main components:

    - **Hubs**: Store unique business keys (e.g., Customer ID, VIN)
    - **Links**: Capture relationships between hubs
    - **Satellites**: Store descriptive attributes with full history
    """)

    # Schema diagram
    st.markdown("### Entity Relationship Diagram")
    render_schema_diagram()

    st.markdown("---")

    # Table details
    st.markdown("### Table Details")

    table_type = st.selectbox(
        "Select Table Type",
        ["Hubs", "Links", "Satellites"]
    )

    if table_type == "Hubs":
        hub_data = [
            {"Table": "HUB_CUSTOMER", "Business Key": "customer_id", "Description": "Unique customer identifier"},
            {"Table": "HUB_VEHICLE", "Business Key": "vin", "Description": "Vehicle Identification Number"},
            {"Table": "HUB_ORDER", "Business Key": "order_number", "Description": "Order reference number"},
            {"Table": "HUB_PART", "Business Key": "part_number", "Description": "Part/component identifier"},
            {"Table": "HUB_SUPPLIER", "Business Key": "supplier_id", "Description": "Supplier identifier"},
            {"Table": "HUB_STATION", "Business Key": "station_code", "Description": "Assembly station code"},
        ]
        st.table(pd.DataFrame(hub_data))

    elif table_type == "Links":
        link_data = [
            {"Table": "LINK_ORDER", "Connected Hubs": "Customer, Vehicle, Order", "Description": "Customer places order for vehicle"},
            {"Table": "LINK_BOM", "Connected Hubs": "Vehicle, Part", "Description": "Bill of Materials - parts needed"},
            {"Table": "LINK_PART_SUPPLIER", "Connected Hubs": "Part, Supplier", "Description": "Supplier provides part"},
            {"Table": "LINK_ASSEMBLY", "Connected Hubs": "Vehicle, Station, Part", "Description": "Assembly event at station"},
            {"Table": "LINK_DELIVERY", "Connected Hubs": "Vehicle, Customer", "Description": "Delivery to customer"},
        ]
        st.table(pd.DataFrame(link_data))

    else:  # Satellites
        sat_data = [
            {"Table": "SAT_CUSTOMER", "Parent": "HUB_CUSTOMER", "Attributes": "first_name, last_name, email, phone, address"},
            {"Table": "SAT_VEHICLE", "Parent": "HUB_VEHICLE", "Attributes": "model, color, options, status, config_hash"},
            {"Table": "SAT_ORDER", "Parent": "HUB_ORDER", "Attributes": "status, total_price, order_date, estimated_delivery"},
            {"Table": "SAT_PART", "Parent": "HUB_PART", "Attributes": "name, description, category, unit_cost"},
            {"Table": "SAT_LINK_ASSEMBLY", "Parent": "LINK_ASSEMBLY", "Attributes": "start_time, end_time, result, worker_id"},
            {"Table": "SAT_LINK_DELIVERY", "Parent": "LINK_DELIVERY", "Attributes": "carrier, tracking_number, shipped_at, delivered_at"},
        ]
        st.table(pd.DataFrame(sat_data))


def render_audit_tab():
    """Render the audit trail tab"""
    st.markdown("### Audit Trail")

    st.markdown("""
    Data Vault preserves complete history through satellite tables.
    Each change creates a new record with timestamps, enabling point-in-time queries.
    """)

    orders = st.session_state.get("prod_orders", [])

    if not orders:
        st.info("No audit data yet. Place orders to see the audit trail.")
        return

    # Select an order to view history
    order_options = [f"{o['order'].order_number} - {o['vehicle'].vin}" for o in orders]
    selected = st.selectbox("Select Order", order_options)

    if selected:
        idx = order_options.index(selected)
        order_data = orders[idx]
        order = order_data["order"]
        vehicle = order_data["vehicle"]

        st.markdown("### Order Timeline")

        # Simulated timeline events
        events = [
            {"time": order.order_date, "event": "Order Created", "table": "HUB_ORDER, SAT_ORDER"},
            {"time": order.order_date, "event": "Vehicle Configured", "table": "HUB_VEHICLE, SAT_VEHICLE"},
            {"time": order.order_date, "event": "Customer Linked", "table": "LINK_ORDER"},
        ]

        if order.status not in ["PENDING", "CONFIRMED"]:
            events.append({
                "time": order.order_date,
                "event": "Production Started",
                "table": "SAT_VEHICLE, SAT_ORDER"
            })

        if order.status == "DELIVERED":
            events.append({
                "time": order.actual_delivery or order.order_date,
                "event": "Delivery Confirmed",
                "table": "SAT_LINK_DELIVERY, SAT_ORDER"
            })

        for event in events:
            st.markdown(f"""
            <div style="
                border-left: 3px solid #1E88E5;
                padding: 10px 15px;
                margin: 10px 0;
                background: #f9f9f9;
            ">
                <strong>{event['event']}</strong><br>
                <span style="color: #666; font-size: 0.9em;">
                    Tables: {event['table']}
                </span>
            </div>
            """, unsafe_allow_html=True)


def render_query_tab():
    """Render the query builder tab"""
    st.markdown("### Query Builder")

    st.markdown("""
    Sample queries for exploring the Data Vault. These would execute against Snowflake in production mode.
    """)

    query_options = {
        "Customer 360": """
SELECT
    hc.CUSTOMER_ID,
    sc.FIRST_NAME || ' ' || sc.LAST_NAME AS CUSTOMER_NAME,
    sc.EMAIL,
    COUNT(DISTINCT lo.ORDER_LK) AS TOTAL_ORDERS,
    SUM(so.TOTAL_PRICE) AS LIFETIME_VALUE
FROM HUB_CUSTOMER hc
LEFT JOIN SAT_CUSTOMER sc ON hc.CUSTOMER_HK = sc.CUSTOMER_HK
LEFT JOIN LINK_ORDER lo ON hc.CUSTOMER_HK = lo.CUSTOMER_HK
LEFT JOIN SAT_ORDER so ON lo.ORDER_HK = so.ORDER_HK
WHERE sc.LOAD_END_DTS IS NULL
GROUP BY hc.CUSTOMER_ID, sc.FIRST_NAME, sc.LAST_NAME, sc.EMAIL;
        """,
        "Vehicle History": """
SELECT
    hv.VIN,
    sv.STATUS,
    sv.LOAD_DTS AS STATUS_CHANGED_AT,
    sv.RECORD_SOURCE
FROM HUB_VEHICLE hv
JOIN SAT_VEHICLE sv ON hv.VEHICLE_HK = sv.VEHICLE_HK
WHERE hv.VIN = :vin
ORDER BY sv.LOAD_DTS;
        """,
        "Production Status": """
SELECT
    hs.STATION_CODE,
    ss.NAME AS STATION_NAME,
    COUNT(DISTINCT la.VEHICLE_HK) AS VEHICLES_PROCESSED,
    AVG(TIMESTAMPDIFF('MINUTE', sla.START_TIME, sla.END_TIME)) AS AVG_CYCLE_TIME
FROM HUB_STATION hs
JOIN SAT_STATION ss ON hs.STATION_HK = ss.STATION_HK
LEFT JOIN LINK_ASSEMBLY la ON hs.STATION_HK = la.STATION_HK
LEFT JOIN SAT_LINK_ASSEMBLY sla ON la.ASSEMBLY_LK = sla.ASSEMBLY_LK
WHERE ss.LOAD_END_DTS IS NULL
GROUP BY hs.STATION_CODE, ss.NAME
ORDER BY ss.SEQUENCE_ORDER;
        """,
        "Parts Consumption": """
SELECT
    hp.PART_NUMBER,
    sp.NAME AS PART_NAME,
    sp.CATEGORY,
    COUNT(DISTINCT lb.VEHICLE_HK) AS VEHICLES_USING,
    SUM(slb.QUANTITY) AS TOTAL_QUANTITY,
    SUM(slb.QUANTITY * sp.UNIT_COST) AS TOTAL_COST
FROM HUB_PART hp
JOIN SAT_PART sp ON hp.PART_HK = sp.PART_HK
LEFT JOIN LINK_BOM lb ON hp.PART_HK = lb.PART_HK
LEFT JOIN SAT_LINK_BOM slb ON lb.BOM_LK = slb.BOM_LK
WHERE sp.LOAD_END_DTS IS NULL
GROUP BY hp.PART_NUMBER, sp.NAME, sp.CATEGORY
ORDER BY TOTAL_COST DESC;
        """
    }

    selected_query = st.selectbox("Select Query Template", list(query_options.keys()))

    st.code(query_options[selected_query], language="sql")

    st.info("In production mode, these queries would execute against Snowflake and return live results.")


def calculate_record_counts(orders):
    """Calculate simulated record counts based on orders"""
    counts = {
        "HUB_CUSTOMER": 0,
        "HUB_VEHICLE": 0,
        "HUB_ORDER": 0,
        "HUB_PART": 20,  # Pre-seeded
        "HUB_SUPPLIER": 6,  # Pre-seeded
        "HUB_STATION": 8,  # Pre-seeded
        "LINK_ORDER": 0,
        "LINK_BOM": 0,
        "LINK_PART_SUPPLIER": 20,  # Pre-seeded
        "LINK_ASSEMBLY": 0,
        "LINK_DELIVERY": 0,
        "SAT_CUSTOMER": 0,
        "SAT_VEHICLE": 0,
        "SAT_ORDER": 0,
        "SAT_PART": 20,  # Pre-seeded
        "SAT_SUPPLIER": 6,  # Pre-seeded
        "SAT_STATION": 8,  # Pre-seeded
        "SAT_LINK_ASSEMBLY": 0,
        "SAT_LINK_DELIVERY": 0,
        "SAT_LINK_BOM": 0,
    }

    # Unique customers
    customer_ids = set()
    for o in orders:
        customer_ids.add(o["customer"].customer_id)

    counts["HUB_CUSTOMER"] = len(customer_ids)
    counts["SAT_CUSTOMER"] = len(customer_ids)

    # Orders and vehicles
    counts["HUB_ORDER"] = len(orders)
    counts["HUB_VEHICLE"] = len(orders)
    counts["LINK_ORDER"] = len(orders)

    # Satellites with history
    for o in orders:
        # Each status change adds a satellite record
        status_changes = 1  # At least one
        if o["order"].status in ["IN_PRODUCTION", "QUALITY_CHECK", "READY_FOR_DELIVERY", "SHIPPED", "DELIVERED"]:
            status_changes += 1
        if o["order"].status in ["READY_FOR_DELIVERY", "SHIPPED", "DELIVERED"]:
            status_changes += 1
        if o["order"].status in ["SHIPPED", "DELIVERED"]:
            status_changes += 1
        if o["order"].status == "DELIVERED":
            status_changes += 1

        counts["SAT_ORDER"] += status_changes
        counts["SAT_VEHICLE"] += status_changes

        # BOM entries (87 parts per vehicle as per spec)
        counts["LINK_BOM"] += 87
        counts["SAT_LINK_BOM"] += 87

        # Assembly records
        current_station = o.get("current_station", 0)
        counts["LINK_ASSEMBLY"] += current_station
        counts["SAT_LINK_ASSEMBLY"] += current_station * 2  # Start + complete

        # Delivery
        if o["order"].status in ["SHIPPED", "DELIVERED"]:
            counts["LINK_DELIVERY"] += 1
            counts["SAT_LINK_DELIVERY"] += 1 if o["order"].status == "SHIPPED" else 2

    return counts
