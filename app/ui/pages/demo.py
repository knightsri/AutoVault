"""Demo mode page for AutoVault"""
import streamlit as st
import time
from app.demo.engine import DemoEngine
from app.demo.steps import get_step, get_total_steps
from app.ui.components.narrator import render_narrator
from app.ui.components.playback import render_playback_controls
from app.ui.components.car_configurator import render_vehicle_display, render_config_summary
from app.ui.components.assembly_view import render_assembly_view
from app.ui.components.data_vault_viz import render_data_vault_viz
from app.ui.components.metrics import render_metrics
from app.config import VEHICLE_MODELS, COLORS, DEMO_CUSTOMER


def render_demo_page():
    """Render the demo mode page"""
    engine = DemoEngine()
    step = engine.get_current_step()

    # Main layout: visualization on left, narrator on right
    viz_col, narrator_col = st.columns([2, 1])

    with viz_col:
        render_visualization(step, engine)

    with narrator_col:
        render_narrator(step)
        st.markdown("---")
        render_metrics(engine.get_record_counts())

    st.markdown("---")

    # Playback controls
    render_playback_controls(
        current_step=st.session_state.demo_step,
        is_playing=st.session_state.demo_playing,
        speed=st.session_state.demo_speed,
        on_prev=engine.prev_step,
        on_play_pause=engine.toggle_play,
        on_next=engine.next_step,
        on_speed_change=engine.set_speed,
        on_step_jump=engine.go_to_step
    )

    # Auto-advance logic
    if st.session_state.demo_playing:
        duration = step.duration_sec / st.session_state.demo_speed
        time.sleep(min(duration, 2))  # Cap at 2 seconds for responsiveness
        if st.session_state.demo_step < get_total_steps():
            engine.next_step()
            st.rerun()
        elif st.session_state.demo_loop:
            engine.reset()
            st.rerun()
        else:
            engine.pause()


def render_visualization(step, engine):
    """Render the appropriate visualization for the current step"""
    viz_type = step.visualization

    if viz_type == "intro":
        render_intro_viz()

    elif viz_type == "customer":
        render_customer_viz()

    elif viz_type in ["model_select", "color_select", "options_select", "review"]:
        render_configuration_viz(step, engine)

    elif viz_type == "order_placed":
        render_order_placed_viz(engine)

    elif viz_type == "bom":
        render_bom_viz(engine)

    elif viz_type in ["assembly_start", "assembly_progress", "paint", "interior", "qc"]:
        render_assembly_viz(engine)

    elif viz_type in ["ready", "shipping"]:
        render_shipping_viz(engine)

    elif viz_type == "delivered":
        render_delivered_viz(engine)


def render_intro_viz():
    """Render the intro visualization"""
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #1E88E5 0%, #1565C0 100%);
        padding: 60px 40px;
        border-radius: 15px;
        text-align: center;
        color: white;
    ">
        <div style="font-size: 4em; margin-bottom: 20px;">🚗</div>
        <h1 style="margin: 0; font-size: 2.5em;">AutoVault</h1>
        <p style="font-size: 1.3em; opacity: 0.9; margin-top: 10px;">
            Data Vault 2.0 in Motion
        </p>
        <div style="
            margin-top: 30px;
            padding: 20px;
            background: rgba(255,255,255,0.1);
            border-radius: 10px;
        ">
            <p style="margin: 0; font-size: 1.1em;">
                Watch a complete car manufacturing journey - from customer configuration to delivery -
                while learning how Data Vault 2.0 captures every moment.
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_customer_viz():
    """Render the customer arrival visualization"""
    customer = DEMO_CUSTOMER

    st.markdown(f"""
    <div style="
        background: #f5f5f5;
        padding: 30px;
        border-radius: 15px;
        text-align: center;
    ">
        <div style="font-size: 5em; margin-bottom: 20px;">👤</div>
        <h2 style="margin: 0; color: #333;">{customer['first_name']} {customer['last_name']}</h2>
        <p style="color: #666; margin-top: 10px;">Customer ID: {customer['customer_id']}</p>
        <div style="
            margin-top: 20px;
            padding: 15px;
            background: white;
            border-radius: 10px;
            text-align: left;
            max-width: 400px;
            margin-left: auto;
            margin-right: auto;
        ">
            <p style="margin: 5px 0;"><strong>📧</strong> {customer['email']}</p>
            <p style="margin: 5px 0;"><strong>📱</strong> {customer['phone']}</p>
            <p style="margin: 5px 0;"><strong>📍</strong> {customer['address']}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_configuration_viz(step, engine):
    """Render configuration steps visualization"""
    config = st.session_state.demo_config

    if step.visualization == "model_select":
        st.markdown("### Selecting Vehicle Model...")
        if config.get("model"):
            model = VEHICLE_MODELS[config["model"]["code"]]
            st.success(f"Selected: **{model['name']}** - ${model['base_price']:,}")
            render_vehicle_display(
                config["model"]["code"],
                "SLV",  # Default color
                [],
                "Configuring..."
            )
        else:
            st.info("Choosing a model...")

    elif step.visualization == "color_select":
        if config.get("model") and config.get("color"):
            color = COLORS[config["color"]["code"]]
            st.success(f"Color: **{color['name']}**")
            render_vehicle_display(
                config["model"]["code"],
                config["color"]["code"],
                [],
                "Configuring..."
            )

    elif step.visualization == "options_select":
        if config.get("model") and config.get("color"):
            render_vehicle_display(
                config["model"]["code"],
                config["color"]["code"],
                [opt["code"] for opt in config.get("options", [])],
                "Adding Options..."
            )
            if config.get("options"):
                st.success(f"Options: {', '.join([opt['name'] for opt in config['options']])}")

    elif step.visualization == "review":
        if config.get("model") and config.get("color"):
            col1, col2 = st.columns([1, 1])
            with col1:
                render_vehicle_display(
                    config["model"]["code"],
                    config["color"]["code"],
                    [opt["code"] for opt in config.get("options", [])],
                    "Ready to Order"
                )
            with col2:
                total = engine.calculate_total_price()
                st.markdown(f"""
                <div style="
                    background: #E8F5E9;
                    padding: 20px;
                    border-radius: 10px;
                    text-align: center;
                ">
                    <h3 style="margin: 0;">Configuration Complete</h3>
                    <div style="font-size: 2em; color: #4CAF50; margin: 15px 0;">
                        ${total:,}
                    </div>
                    <p style="color: #666;">Estimated Build: 8 days</p>
                </div>
                """, unsafe_allow_html=True)


def render_order_placed_viz(engine):
    """Render order confirmation visualization"""
    vehicle = st.session_state.demo_vehicle
    order = st.session_state.demo_order

    if vehicle and order:
        col1, col2 = st.columns([1, 1])
        with col1:
            render_vehicle_display(
                vehicle.model_code,
                vehicle.color_code,
                vehicle.options,
                "ORDERED"
            )
        with col2:
            st.markdown(f"""
            <div style="
                background: #4CAF50;
                color: white;
                padding: 30px;
                border-radius: 15px;
                text-align: center;
            ">
                <div style="font-size: 3em; margin-bottom: 15px;">✓</div>
                <h2 style="margin: 0;">Order Confirmed!</h2>
                <p style="margin: 15px 0;">Order #: {order.order_number}</p>
                <div style="
                    background: rgba(255,255,255,0.2);
                    padding: 15px;
                    border-radius: 8px;
                    margin-top: 15px;
                ">
                    <p style="margin: 0; font-size: 0.9em;">VIN</p>
                    <p style="margin: 5px 0; font-family: monospace; font-size: 1.1em;">
                        {vehicle.vin}
                    </p>
                </div>
            </div>
            """, unsafe_allow_html=True)


def render_bom_viz(engine):
    """Render bill of materials visualization"""
    st.markdown("""
    <div style="
        background: #F3E5F5;
        padding: 30px;
        border-radius: 15px;
        text-align: center;
    ">
        <h2 style="color: #6A1B9A; margin-bottom: 20px;">Bill of Materials Explosion</h2>
        <div style="font-size: 3em; margin: 20px;">🔧</div>
        <div style="
            display: flex;
            justify-content: center;
            gap: 20px;
            flex-wrap: wrap;
            margin-top: 20px;
        ">
            <div style="background: white; padding: 15px; border-radius: 8px;">
                <div style="font-size: 2em; color: #6A1B9A;">87</div>
                <div style="font-size: 0.9em; color: #666;">Parts Identified</div>
            </div>
            <div style="background: white; padding: 15px; border-radius: 8px;">
                <div style="font-size: 2em; color: #6A1B9A;">8</div>
                <div style="font-size: 0.9em; color: #666;">Assembly Stations</div>
            </div>
            <div style="background: white; padding: 15px; border-radius: 8px;">
                <div style="font-size: 2em; color: #6A1B9A;">6</div>
                <div style="font-size: 0.9em; color: #666;">Suppliers</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_assembly_viz(engine):
    """Render assembly progress visualization"""
    vehicle = st.session_state.demo_vehicle

    if vehicle:
        render_vehicle_display(
            vehicle.model_code,
            vehicle.color_code,
            vehicle.options,
            vehicle.status
        )

    render_assembly_view(st.session_state.demo_current_station)


def render_shipping_viz(engine):
    """Render shipping visualization"""
    delivery = st.session_state.demo_delivery
    vehicle = st.session_state.demo_vehicle

    if vehicle:
        render_vehicle_display(
            vehicle.model_code,
            vehicle.color_code,
            vehicle.options,
            vehicle.status
        )

    if delivery:
        st.markdown(f"""
        <div style="
            background: #E3F2FD;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
            margin-top: 20px;
        ">
            <div style="font-size: 2em;">🚚</div>
            <h3 style="margin: 10px 0;">Shipping Details</h3>
            <p><strong>Carrier:</strong> {delivery.carrier}</p>
            <p><strong>Tracking:</strong> {delivery.tracking_number}</p>
        </div>
        """, unsafe_allow_html=True)


def render_delivered_viz(engine):
    """Render delivery confirmation visualization"""
    customer = st.session_state.demo_customer
    vehicle = st.session_state.demo_vehicle

    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #4CAF50 0%, #388E3C 100%);
        padding: 40px;
        border-radius: 15px;
        text-align: center;
        color: white;
    ">
        <div style="font-size: 4em; margin-bottom: 20px;">🎉</div>
        <h1 style="margin: 0;">Delivery Complete!</h1>
        <p style="font-size: 1.2em; margin-top: 15px;">
            {customer.first_name if customer else 'Customer'} has received their new vehicle
        </p>
        <div style="
            background: rgba(255,255,255,0.2);
            padding: 20px;
            border-radius: 10px;
            margin-top: 20px;
        ">
            <p style="margin: 0;">VIN: {vehicle.vin if vehicle else 'N/A'}</p>
            <p style="margin: 5px 0;">
                {vehicle.model_name if vehicle else ''} in {vehicle.color_name if vehicle else ''}
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Show Data Vault record counts
    st.markdown("---")
    st.markdown("### Final Data Vault State")
    render_data_vault_viz(engine.get_record_counts())
