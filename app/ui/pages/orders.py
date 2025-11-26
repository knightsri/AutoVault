"""Orders tracking page for production mode"""
import streamlit as st
from datetime import datetime
from app.config import STATIONS, COLORS
from app.ui.components.assembly_view import render_assembly_view


def render_orders_page():
    """Render the orders tracking page"""
    st.markdown("## 📋 My Orders")

    if "prod_orders" not in st.session_state:
        st.session_state.prod_orders = []

    orders = st.session_state.prod_orders

    if not orders:
        st.info("No orders yet. Configure and order a vehicle to see it here!")
        return

    # Order list
    for idx, order_data in enumerate(orders):
        order = order_data["order"]
        vehicle = order_data["vehicle"]
        customer = order_data["customer"]
        current_station = order_data.get("current_station", 0)

        color = COLORS.get(vehicle.color_code, {"hex": "#ccc"})

        with st.expander(
            f"**{order.order_number}** - {vehicle.model_name} ({vehicle.color_name}) - {order.status}",
            expanded=idx == 0
        ):
            col1, col2 = st.columns([1, 2])

            with col1:
                # Vehicle preview
                st.markdown(f"""
                <div style="
                    background: linear-gradient(135deg, {color['hex']} 0%, #333 100%);
                    padding: 30px;
                    border-radius: 15px;
                    text-align: center;
                    color: white;
                ">
                    <div style="font-size: 3em;">🚗</div>
                    <h3 style="margin: 10px 0;">{vehicle.model_name}</h3>
                    <p>{vehicle.color_name}</p>
                </div>
                """, unsafe_allow_html=True)

                # Order details
                st.markdown("### Order Details")
                st.markdown(f"**Order #:** {order.order_number}")
                st.markdown(f"**VIN:** `{vehicle.vin}`")
                st.markdown(f"**Total:** ${order.total_price:,}")
                st.markdown(f"**Order Date:** {order.order_date.strftime('%Y-%m-%d')}")
                if order.estimated_delivery:
                    st.markdown(f"**Est. Delivery:** {order.estimated_delivery}")

            with col2:
                # Status and progress
                st.markdown("### Build Status")

                status_color = {
                    "PENDING": "#9E9E9E",
                    "CONFIRMED": "#2196F3",
                    "IN_PRODUCTION": "#FF9800",
                    "QUALITY_CHECK": "#9C27B0",
                    "READY_FOR_DELIVERY": "#4CAF50",
                    "SHIPPED": "#00BCD4",
                    "DELIVERED": "#4CAF50"
                }.get(order.status, "#9E9E9E")

                st.markdown(f"""
                <div style="
                    background: {status_color};
                    color: white;
                    padding: 10px 20px;
                    border-radius: 20px;
                    display: inline-block;
                    margin-bottom: 15px;
                ">
                    {order.status}
                </div>
                """, unsafe_allow_html=True)

                # Assembly progress
                if order.status in ["IN_PRODUCTION", "QUALITY_CHECK"]:
                    render_assembly_view(current_station)

                # Simulate progress button (for demo purposes)
                if order.status not in ["DELIVERED"]:
                    if st.button(f"Simulate Progress", key=f"sim_{idx}"):
                        advance_order(order_data)
                        st.rerun()

            # Options
            if vehicle.options:
                st.markdown("### Options")
                from app.config import OPTIONS
                for opt_code in vehicle.options:
                    opt = OPTIONS.get(opt_code, {})
                    st.markdown(f"- {opt.get('name', opt_code)}")


def advance_order(order_data):
    """Advance an order to the next stage (simulation)"""
    order = order_data["order"]
    vehicle = order_data["vehicle"]
    current_station = order_data.get("current_station", 0)

    station_list = list(STATIONS.keys())

    if order.status == "CONFIRMED":
        order.status = "IN_PRODUCTION"
        vehicle.status = "IN_PRODUCTION"
        order_data["current_station"] = 1

    elif order.status == "IN_PRODUCTION":
        if current_station < 7:
            order_data["current_station"] = current_station + 1
        else:
            order.status = "QUALITY_CHECK"
            order_data["current_station"] = 8

    elif order.status == "QUALITY_CHECK":
        order.status = "READY_FOR_DELIVERY"
        vehicle.status = "READY"

    elif order.status == "READY_FOR_DELIVERY":
        order.status = "SHIPPED"
        vehicle.status = "SHIPPED"

    elif order.status == "SHIPPED":
        order.status = "DELIVERED"
        vehicle.status = "DELIVERED"
        order.actual_delivery = datetime.now().date()
