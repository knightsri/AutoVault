"""Production floor dashboard page"""
import streamlit as st
from datetime import datetime
from app.config import STATIONS
from app.ui.components.assembly_view import render_assembly_view


def render_production_page():
    """Render the production floor dashboard"""
    st.markdown("## 🏭 Production Floor")

    # Get all orders in production
    if "prod_orders" not in st.session_state:
        st.session_state.prod_orders = []

    orders = st.session_state.prod_orders
    in_production = [o for o in orders if o["order"].status in ["IN_PRODUCTION", "QUALITY_CHECK"]]

    # Summary metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("In Production", len(in_production))

    with col2:
        completed_today = len([o for o in orders if o["order"].status == "DELIVERED"])
        st.metric("Completed Today", completed_today)

    with col3:
        ready_to_ship = len([o for o in orders if o["order"].status == "READY_FOR_DELIVERY"])
        st.metric("Ready to Ship", ready_to_ship)

    with col4:
        total_orders = len(orders)
        st.metric("Total Orders", total_orders)

    st.markdown("---")

    # Station status
    st.markdown("### Station Status")

    station_cols = st.columns(8)
    station_list = list(STATIONS.items())

    for idx, (code, station) in enumerate(station_list):
        with station_cols[idx]:
            # Count vehicles at this station
            vehicles_at_station = sum(
                1 for o in in_production
                if o.get("current_station", 0) == idx + 1
            )

            status_color = "#4CAF50" if vehicles_at_station == 0 else "#FF9800"

            st.markdown(f"""
            <div style="
                background: #f5f5f5;
                padding: 15px;
                border-radius: 10px;
                text-align: center;
                border-top: 4px solid {status_color};
            ">
                <div style="font-size: 1.5em; font-weight: bold;">{vehicles_at_station}</div>
                <div style="font-size: 0.75em; color: #666;">{station['name']}</div>
                <div style="font-size: 0.65em; color: #999;">{station['cycle_time_min']} min</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")

    # Vehicles in production
    st.markdown("### Vehicles in Production")

    if not in_production:
        st.info("No vehicles currently in production")
    else:
        for order_data in in_production:
            order = order_data["order"]
            vehicle = order_data["vehicle"]
            current_station = order_data.get("current_station", 0)

            with st.expander(f"VIN: {vehicle.vin} - Station {current_station}/8"):
                col1, col2 = st.columns([1, 2])

                with col1:
                    st.markdown(f"**Model:** {vehicle.model_name}")
                    st.markdown(f"**Color:** {vehicle.color_name}")
                    st.markdown(f"**Order:** {order.order_number}")

                with col2:
                    render_assembly_view(current_station)

    st.markdown("---")

    # Assembly queue
    st.markdown("### Assembly Queue")

    pending = [o for o in orders if o["order"].status == "CONFIRMED"]

    if pending:
        for order_data in pending:
            order = order_data["order"]
            vehicle = order_data["vehicle"]

            st.markdown(f"""
            <div style="
                background: #E3F2FD;
                padding: 10px 15px;
                border-radius: 5px;
                margin: 5px 0;
                display: flex;
                justify-content: space-between;
                align-items: center;
            ">
                <span><strong>{vehicle.vin}</strong> - {vehicle.model_name}</span>
                <span style="color: #666;">Waiting to start</span>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.info("No vehicles waiting in queue")
