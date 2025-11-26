"""Vehicle configurator page for production mode"""
import streamlit as st
from datetime import datetime, timedelta
import random
import string

from app.config import VEHICLE_MODELS, COLORS, OPTIONS
from app.data.models import Customer, Vehicle, Order, generate_hash_key


def render_configure_page():
    """Render the vehicle configuration page"""
    st.markdown("## 🚗 Configure Your Vehicle")

    # Initialize session state for production mode
    if "prod_config" not in st.session_state:
        st.session_state.prod_config = {
            "model": None,
            "color": None,
            "options": []
        }
    if "prod_customer" not in st.session_state:
        st.session_state.prod_customer = None
    if "prod_orders" not in st.session_state:
        st.session_state.prod_orders = []

    config = st.session_state.prod_config

    # Model selection
    st.markdown("### Select Model")
    model_cols = st.columns(3)

    for idx, (code, model) in enumerate(VEHICLE_MODELS.items()):
        with model_cols[idx % 3]:
            is_selected = config["model"] == code
            if st.button(
                f"**{model['name']}**\n${model['base_price']:,}\n{model['build_time_days']} days build",
                key=f"prod_model_{code}",
                type="primary" if is_selected else "secondary",
                use_container_width=True
            ):
                config["model"] = code

    st.markdown("---")

    # Color selection
    st.markdown("### Select Color")
    color_cols = st.columns(7)

    for idx, (code, color) in enumerate(COLORS.items()):
        with color_cols[idx]:
            is_selected = config["color"] == code
            border = "3px solid #1E88E5" if is_selected else "1px solid #ddd"
            upcharge = f"+${color['upcharge']}" if color['upcharge'] > 0 else "Included"

            st.markdown(f"""
            <div style="
                text-align: center;
                padding: 10px 5px;
                border-radius: 8px;
                border: {border};
                background: white;
            ">
                <div style="
                    width: 40px;
                    height: 40px;
                    background: {color['hex']};
                    border-radius: 50%;
                    margin: 0 auto 8px;
                    border: 2px solid #333;
                "></div>
                <div style="font-size: 0.75em; font-weight: bold;">{color['name']}</div>
                <div style="font-size: 0.65em; color: #666;">{upcharge}</div>
            </div>
            """, unsafe_allow_html=True)

            if st.button("Select", key=f"prod_color_{code}", use_container_width=True):
                config["color"] = code

    st.markdown("---")

    # Options selection
    st.markdown("### Option Packages")
    opt_cols = st.columns(2)

    for idx, (code, opt) in enumerate(OPTIONS.items()):
        with opt_cols[idx % 2]:
            is_selected = code in config["options"]
            if st.checkbox(
                f"**{opt['name']}** (+${opt['price']:,})",
                value=is_selected,
                key=f"prod_opt_{code}",
                help=opt['description']
            ):
                if code not in config["options"]:
                    config["options"].append(code)
            else:
                if code in config["options"]:
                    config["options"].remove(code)

    st.markdown("---")

    # Summary and order
    col1, col2 = st.columns([2, 1])

    with col1:
        if config["model"] and config["color"]:
            model = VEHICLE_MODELS[config["model"]]
            color = COLORS[config["color"]]

            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, {color['hex']} 0%, #333 100%);
                padding: 40px;
                border-radius: 15px;
                text-align: center;
                color: white;
            ">
                <div style="font-size: 4em;">🚗</div>
                <h2 style="margin: 15px 0;">{model['name']}</h2>
                <p style="opacity: 0.9;">{color['name']}</p>
            </div>
            """, unsafe_allow_html=True)

            if config["options"]:
                opt_names = [OPTIONS[c]["name"] for c in config["options"]]
                st.info(f"**Options:** {', '.join(opt_names)}")

    with col2:
        # Price calculation
        base_price = VEHICLE_MODELS[config["model"]]["base_price"] if config["model"] else 0
        color_upcharge = COLORS[config["color"]]["upcharge"] if config["color"] else 0
        options_price = sum(OPTIONS[c]["price"] for c in config["options"])
        total_price = base_price + color_upcharge + options_price

        st.markdown("### Price Summary")
        st.markdown(f"Base Price: **${base_price:,}**")
        if color_upcharge > 0:
            st.markdown(f"Color Upcharge: **${color_upcharge:,}**")
        if options_price > 0:
            st.markdown(f"Options: **${options_price:,}**")

        st.markdown("---")
        st.markdown(f"## Total: ${total_price:,}")

        if config["model"]:
            build_days = VEHICLE_MODELS[config["model"]]["build_time_days"]
            est_delivery = (datetime.now() + timedelta(days=build_days)).strftime("%B %d, %Y")
            st.markdown(f"*Est. Delivery: {est_delivery}*")

        st.markdown("---")

        # Customer info form
        with st.expander("Customer Information", expanded=True):
            first_name = st.text_input("First Name", key="cust_first")
            last_name = st.text_input("Last Name", key="cust_last")
            email = st.text_input("Email", key="cust_email")
            phone = st.text_input("Phone", key="cust_phone")

        # Place order button
        can_order = (
            config["model"] and
            config["color"] and
            first_name and
            last_name and
            email
        )

        if st.button(
            "🛒 Place Order",
            type="primary",
            disabled=not can_order,
            use_container_width=True
        ):
            # Create customer
            customer_id = f"CUST-{datetime.now().strftime('%Y%m%d')}-{random.randint(1000, 9999)}"
            customer = Customer(
                customer_id=customer_id,
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone or "",
                address=""
            )
            st.session_state.prod_customer = customer

            # Create VIN
            chars = string.ascii_uppercase + string.digits
            chars = chars.replace('I', '').replace('O', '').replace('Q', '')
            vin = '1AV' + ''.join(random.choices(chars, k=14))

            # Create vehicle
            vehicle = Vehicle(
                vin=vin,
                model_code=config["model"],
                model_name=VEHICLE_MODELS[config["model"]]["name"],
                color_code=config["color"],
                color_name=COLORS[config["color"]]["name"],
                options=config["options"].copy(),
                status="ORDERED"
            )

            # Create order
            order_number = f"ORD-{datetime.now().strftime('%Y%m%d')}-{random.randint(10000, 99999)}"
            build_days = VEHICLE_MODELS[config["model"]]["build_time_days"]

            order = Order(
                order_number=order_number,
                customer_id=customer_id,
                vin=vin,
                status="CONFIRMED",
                total_price=total_price,
                estimated_delivery=(datetime.now() + timedelta(days=build_days)).date()
            )

            # Store order
            st.session_state.prod_orders.append({
                "customer": customer,
                "vehicle": vehicle,
                "order": order,
                "current_station": 0,
                "assemblies": []
            })

            # Reset config
            st.session_state.prod_config = {"model": None, "color": None, "options": []}

            st.success(f"Order {order_number} placed successfully!")
            st.info(f"Your VIN: **{vin}**")
            st.balloons()

        if not can_order:
            st.caption("Please complete all required fields")
