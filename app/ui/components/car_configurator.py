"""Car configurator component for AutoVault"""
import streamlit as st
from typing import Dict, Any, List, Optional
from app.config import VEHICLE_MODELS, COLORS, OPTIONS


def render_car_configurator(
    selected_model: Optional[str] = None,
    selected_color: Optional[str] = None,
    selected_options: Optional[List[str]] = None,
    read_only: bool = False,
    on_config_change: Optional[callable] = None
) -> Dict[str, Any]:
    """
    Render the car configurator UI

    Returns:
        Dict with model, color, options, and calculated prices
    """
    if selected_options is None:
        selected_options = []

    config = {
        "model": selected_model,
        "color": selected_color,
        "options": selected_options.copy(),
        "base_price": 0,
        "color_upcharge": 0,
        "options_price": 0,
        "total_price": 0
    }

    st.markdown("### 🚗 Vehicle Configuration")

    # Model selection
    st.markdown("**Select Model**")
    model_cols = st.columns(3)
    for idx, (code, model) in enumerate(VEHICLE_MODELS.items()):
        with model_cols[idx % 3]:
            is_selected = code == selected_model
            button_style = "primary" if is_selected else "secondary"

            if read_only:
                if is_selected:
                    st.success(f"✓ {model['name']}\n${model['base_price']:,}")
            else:
                if st.button(
                    f"{model['name']}\n${model['base_price']:,}",
                    key=f"model_{code}",
                    type=button_style,
                    use_container_width=True
                ):
                    config["model"] = code
                    if on_config_change:
                        on_config_change(config)

    if config["model"]:
        config["base_price"] = VEHICLE_MODELS[config["model"]]["base_price"]

    st.markdown("---")

    # Color selection
    st.markdown("**Select Color**")
    color_cols = st.columns(7)
    for idx, (code, color) in enumerate(COLORS.items()):
        with color_cols[idx]:
            is_selected = code == selected_color
            upcharge_text = f"+${color['upcharge']}" if color['upcharge'] > 0 else "Included"

            if read_only:
                if is_selected:
                    st.markdown(f"""
                    <div style="
                        text-align: center;
                        padding: 10px;
                        border-radius: 8px;
                        border: 3px solid #1E88E5;
                    ">
                        <div style="
                            width: 40px;
                            height: 40px;
                            background: {color['hex']};
                            border-radius: 50%;
                            margin: 0 auto 5px;
                            border: 2px solid #333;
                        "></div>
                        <small>{color['name']}</small>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                border = "3px solid #1E88E5" if is_selected else "1px solid #ddd"
                st.markdown(f"""
                <div style="
                    text-align: center;
                    padding: 5px;
                    border-radius: 8px;
                    border: {border};
                    cursor: pointer;
                ">
                    <div style="
                        width: 30px;
                        height: 30px;
                        background: {color['hex']};
                        border-radius: 50%;
                        margin: 0 auto 5px;
                        border: 1px solid #333;
                    "></div>
                    <small style="font-size: 0.7em;">{color['name'][:8]}</small><br>
                    <small style="font-size: 0.6em; color: #666;">{upcharge_text}</small>
                </div>
                """, unsafe_allow_html=True)

                if st.button("Select", key=f"color_{code}", use_container_width=True):
                    config["color"] = code
                    if on_config_change:
                        on_config_change(config)

    if config["color"]:
        config["color_upcharge"] = COLORS[config["color"]]["upcharge"]

    st.markdown("---")

    # Options selection
    st.markdown("**Option Packages**")
    opt_cols = st.columns(2)
    for idx, (code, opt) in enumerate(OPTIONS.items()):
        with opt_cols[idx % 2]:
            is_selected = code in selected_options

            if read_only:
                if is_selected:
                    st.success(f"✓ {opt['name']} - ${opt['price']:,}")
            else:
                checked = st.checkbox(
                    f"{opt['name']} (+${opt['price']:,})",
                    value=is_selected,
                    key=f"opt_{code}",
                    help=opt['description']
                )
                if checked and code not in config["options"]:
                    config["options"].append(code)
                elif not checked and code in config["options"]:
                    config["options"].remove(code)

    config["options_price"] = sum(
        OPTIONS[code]["price"] for code in config["options"]
    )

    # Calculate total
    config["total_price"] = (
        config["base_price"] +
        config["color_upcharge"] +
        config["options_price"]
    )

    return config


def render_config_summary(config: Dict[str, Any]):
    """Render a summary of the configuration"""
    st.markdown("### 📋 Configuration Summary")

    if config.get("model"):
        model = VEHICLE_MODELS[config["model"]]
        st.markdown(f"**Model:** {model['name']}")

    if config.get("color"):
        color = COLORS[config["color"]]
        st.markdown(f"**Color:** {color['name']}")

    if config.get("options"):
        opts = [OPTIONS[code]["name"] for code in config["options"]]
        st.markdown(f"**Options:** {', '.join(opts)}")

    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Base Price", f"${config.get('base_price', 0):,}")
    with col2:
        st.metric("Add-ons", f"${config.get('color_upcharge', 0) + config.get('options_price', 0):,}")

    st.markdown(f"""
    <div style="
        background: #1E88E5;
        color: white;
        padding: 15px;
        border-radius: 8px;
        text-align: center;
        font-size: 1.5em;
    ">
        <strong>Total: ${config.get('total_price', 0):,}</strong>
    </div>
    """, unsafe_allow_html=True)


def render_vehicle_display(
    model_code: str,
    color_code: str,
    options: List[str],
    status: str = "Configured"
):
    """Render a visual representation of the configured vehicle"""
    model = VEHICLE_MODELS.get(model_code, {})
    color = COLORS.get(color_code, {})

    # Vehicle silhouette with color overlay
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, {color.get('hex', '#ccc')} 0%, #333 100%);
        border-radius: 15px;
        padding: 30px;
        text-align: center;
        margin: 20px 0;
    ">
        <div style="font-size: 4em; filter: drop-shadow(2px 2px 4px rgba(0,0,0,0.3));">
            🚗
        </div>
        <h3 style="color: white; margin: 10px 0;">{model.get('name', 'Vehicle')}</h3>
        <p style="color: rgba(255,255,255,0.8);">{color.get('name', 'Color')}</p>
        <div style="
            background: rgba(255,255,255,0.2);
            border-radius: 20px;
            padding: 5px 15px;
            display: inline-block;
            margin-top: 10px;
        ">
            <span style="color: white;">{status}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Option badges
    if options:
        opt_badges = " ".join([
            f'<span style="background: #FFA000; color: white; padding: 3px 8px; border-radius: 10px; margin: 2px; font-size: 0.8em;">{OPTIONS[code]["name"]}</span>'
            for code in options if code in OPTIONS
        ])
        st.markdown(f"""
        <div style="text-align: center; margin-top: 10px;">
            {opt_badges}
        </div>
        """, unsafe_allow_html=True)
