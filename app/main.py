"""
AutoVault - Data Vault 2.0 in Motion

A self-demonstrating Streamlit application showcasing Data Vault 2.0
methodology through a car manufacturing scenario.

Usage:
    streamlit run app/main.py -- --mode demo
    streamlit run app/main.py -- --mode production
"""
import streamlit as st
import argparse
import sys
from pathlib import Path

# Add app directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.config import APP_SETTINGS
from app.ui.components.header import render_header
from app.ui.pages.demo import render_demo_page
from app.ui.pages.configure import render_configure_page
from app.ui.pages.orders import render_orders_page
from app.ui.pages.production import render_production_page
from app.ui.pages.analytics import render_analytics_page


def parse_args():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(description="AutoVault - Data Vault 2.0 Demo")
    parser.add_argument(
        "--mode",
        choices=["demo", "production"],
        default="demo",
        help="Application mode: demo or production"
    )
    parser.add_argument(
        "--auto-play",
        action="store_true",
        help="Auto-play demo mode"
    )
    parser.add_argument(
        "--loop",
        action="store_true",
        help="Loop demo mode continuously"
    )

    # Streamlit passes extra arguments, so we only parse known args
    args, _ = parser.parse_known_args()
    return args


def configure_page():
    """Configure Streamlit page settings"""
    st.set_page_config(
        page_title=f"{APP_SETTINGS['app_name']} - {APP_SETTINGS['tagline']}",
        page_icon="🚗",
        layout="wide",
        initial_sidebar_state="collapsed"
    )

    # Custom CSS
    st.markdown("""
    <style>
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* Custom styling */
    .stApp {
        max-width: 1400px;
        margin: 0 auto;
    }

    /* Button styling */
    .stButton > button {
        border-radius: 8px;
        font-weight: 500;
    }

    /* Metric styling */
    [data-testid="stMetricValue"] {
        font-size: 1.5rem;
    }

    /* Progress bar */
    .stProgress > div > div {
        background-color: #1E88E5;
    }

    /* Expander styling */
    .streamlit-expanderHeader {
        font-weight: 600;
    }

    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 8px 8px 0 0;
        padding: 8px 16px;
    }

    /* Card-like containers */
    .stMarkdown div[style*="border-radius"] {
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }

    /* Mermaid diagram styling */
    .mermaid {
        background: #f9f9f9;
        padding: 20px;
        border-radius: 8px;
    }
    </style>
    """, unsafe_allow_html=True)


def init_session_state(args):
    """Initialize session state with command line arguments"""
    if "app_mode" not in st.session_state:
        st.session_state.app_mode = args.mode

    if "auto_play" not in st.session_state:
        st.session_state.auto_play = args.auto_play

    if "loop_enabled" not in st.session_state:
        st.session_state.loop_enabled = args.loop

    # Initialize demo state if auto-play is enabled
    if args.auto_play and args.mode == "demo":
        if "demo_playing" not in st.session_state:
            st.session_state.demo_playing = True
        if "demo_loop" not in st.session_state:
            st.session_state.demo_loop = args.loop


def render_demo_mode():
    """Render demo mode"""
    render_demo_page()


def render_production_mode():
    """Render production mode with tabs"""
    tab1, tab2, tab3, tab4 = st.tabs([
        "🚗 Configure",
        "📋 My Orders",
        "🏭 Production",
        "📊 Analytics"
    ])

    with tab1:
        render_configure_page()

    with tab2:
        render_orders_page()

    with tab3:
        render_production_page()

    with tab4:
        render_analytics_page()


def main():
    """Main application entry point"""
    # Parse arguments
    args = parse_args()

    # Configure page
    configure_page()

    # Initialize session state
    init_session_state(args)

    # Render header with mode toggle
    new_mode = render_header(st.session_state.app_mode)
    if new_mode != st.session_state.app_mode:
        st.session_state.app_mode = new_mode
        st.rerun()

    st.markdown("---")

    # Render appropriate mode
    if st.session_state.app_mode == "demo":
        render_demo_mode()
    else:
        render_production_mode()

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; font-size: 0.85em;">
        <strong>AutoVault</strong> - Data Vault 2.0 in Motion<br>
        A demonstration of Data Vault methodology through car manufacturing
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
