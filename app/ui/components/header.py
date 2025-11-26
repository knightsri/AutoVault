"""Header component for AutoVault"""
import streamlit as st


def render_header(mode: str = "demo"):
    """Render the application header"""
    col1, col2, col3 = st.columns([2, 4, 2])

    with col1:
        st.markdown("""
        <div style="display: flex; align-items: center; gap: 10px;">
            <span style="font-size: 2em;">🚗</span>
            <div>
                <h1 style="margin: 0; font-size: 1.5em; color: #1E88E5;">AutoVault</h1>
                <p style="margin: 0; font-size: 0.8em; color: #666;">Data Vault 2.0 in Motion</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="text-align: center; padding-top: 10px;">
            <span style="color: #666; font-size: 0.9em;">
                A demonstration of Data Vault 2.0 methodology through car manufacturing
            </span>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        mode_options = ["Demo", "Production"]
        current_mode = "Demo" if mode == "demo" else "Production"

        selected = st.radio(
            "Mode",
            mode_options,
            index=mode_options.index(current_mode),
            horizontal=True,
            key="mode_toggle",
            label_visibility="collapsed"
        )

        return "demo" if selected == "Demo" else "production"

    return mode


def render_subheader(text: str):
    """Render a styled subheader"""
    st.markdown(f"""
    <h2 style="
        border-bottom: 2px solid #1E88E5;
        padding-bottom: 5px;
        margin-bottom: 15px;
        color: #333;
    ">{text}</h2>
    """, unsafe_allow_html=True)
