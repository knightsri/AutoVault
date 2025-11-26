"""Metrics display components for AutoVault"""
import streamlit as st
from typing import Dict, Any


def render_metrics(record_counts: Dict[str, int], show_all: bool = False):
    """
    Render record count metrics

    Args:
        record_counts: Dict of table name -> record count
        show_all: If True, show all tables; if False, show summary only
    """
    # Calculate totals by type
    hubs_total = sum(v for k, v in record_counts.items() if k.startswith("HUB_"))
    links_total = sum(v for k, v in record_counts.items() if k.startswith("LINK_"))
    sats_total = sum(v for k, v in record_counts.items() if k.startswith("SAT_"))
    grand_total = hubs_total + links_total + sats_total

    # Summary metrics
    st.markdown("### 📊 Data Vault Metrics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(f"""
        <div style="
            background: #E3F2FD;
            padding: 15px;
            border-radius: 8px;
            text-align: center;
            border-left: 4px solid #1E88E5;
        ">
            <div style="font-size: 0.8em; color: #666;">Hubs</div>
            <div style="font-size: 1.8em; font-weight: bold; color: #1E88E5;">{hubs_total:,}</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style="
            background: #F3E5F5;
            padding: 15px;
            border-radius: 8px;
            text-align: center;
            border-left: 4px solid #8E24AA;
        ">
            <div style="font-size: 0.8em; color: #666;">Links</div>
            <div style="font-size: 1.8em; font-weight: bold; color: #8E24AA;">{links_total:,}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div style="
            background: #FFF8E1;
            padding: 15px;
            border-radius: 8px;
            text-align: center;
            border-left: 4px solid #FFA000;
        ">
            <div style="font-size: 0.8em; color: #666;">Satellites</div>
            <div style="font-size: 1.8em; font-weight: bold; color: #FFA000;">{sats_total:,}</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div style="
            background: #E8F5E9;
            padding: 15px;
            border-radius: 8px;
            text-align: center;
            border-left: 4px solid #4CAF50;
        ">
            <div style="font-size: 0.8em; color: #666;">Total</div>
            <div style="font-size: 1.8em; font-weight: bold; color: #4CAF50;">{grand_total:,}</div>
        </div>
        """, unsafe_allow_html=True)

    # Detailed view
    if show_all:
        st.markdown("---")
        render_detailed_metrics(record_counts)


def render_detailed_metrics(record_counts: Dict[str, int]):
    """Render detailed metrics for all tables"""
    # Group by type
    hubs = {k: v for k, v in record_counts.items() if k.startswith("HUB_")}
    links = {k: v for k, v in record_counts.items() if k.startswith("LINK_")}
    sats = {k: v for k, v in record_counts.items() if k.startswith("SAT_")}

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("**Hubs**")
        for table, count in sorted(hubs.items()):
            name = table.replace("HUB_", "")
            st.markdown(f"<span style='color: #1E88E5;'>●</span> {name}: **{count:,}**",
                       unsafe_allow_html=True)

    with col2:
        st.markdown("**Links**")
        for table, count in sorted(links.items()):
            name = table.replace("LINK_", "")
            st.markdown(f"<span style='color: #8E24AA;'>●</span> {name}: **{count:,}**",
                       unsafe_allow_html=True)

    with col3:
        st.markdown("**Satellites**")
        for table, count in sorted(sats.items()):
            name = table.replace("SAT_LINK_", "L_").replace("SAT_", "")
            st.markdown(f"<span style='color: #FFA000;'>●</span> {name}: **{count:,}**",
                       unsafe_allow_html=True)


def render_live_counter(record_counts: Dict[str, int], label: str = "Records"):
    """Render a live-updating counter display"""
    total = sum(record_counts.values())

    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #1E88E5 0%, #1565C0 100%);
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        color: white;
    ">
        <div style="font-size: 0.9em; opacity: 0.9;">{label}</div>
        <div style="font-size: 2.5em; font-weight: bold;">{total:,}</div>
        <div style="font-size: 0.8em; opacity: 0.7;">across Data Vault tables</div>
    </div>
    """, unsafe_allow_html=True)


def render_delta_indicator(current: int, previous: int, label: str = ""):
    """Render a metric with delta indicator"""
    delta = current - previous
    delta_color = "#4CAF50" if delta > 0 else "#F44336" if delta < 0 else "#9E9E9E"
    delta_icon = "↑" if delta > 0 else "↓" if delta < 0 else "→"

    st.markdown(f"""
    <div style="
        display: inline-block;
        padding: 10px 15px;
        background: #f5f5f5;
        border-radius: 5px;
    ">
        <span style="font-size: 0.8em; color: #666;">{label}</span>
        <span style="font-size: 1.3em; font-weight: bold; margin-left: 10px;">{current:,}</span>
        <span style="color: {delta_color}; margin-left: 5px;">
            {delta_icon} {abs(delta)}
        </span>
    </div>
    """, unsafe_allow_html=True)
