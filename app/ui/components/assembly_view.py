"""Assembly view component for AutoVault"""
import streamlit as st
from typing import List, Dict, Any
from app.config import STATIONS


def render_assembly_view(
    current_station: int = 0,
    assembly_data: List[Dict[str, Any]] = None
):
    """
    Render the assembly line visualization

    Args:
        current_station: 1-indexed current station (0 = not started)
        assembly_data: List of assembly progress data
    """
    st.markdown("### 🏭 Assembly Line Progress")

    # Assembly line visualization
    stations = list(STATIONS.items())

    # Create station boxes
    station_html = ""
    for idx, (code, station) in enumerate(stations):
        seq = idx + 1
        if seq < current_station:
            status = "completed"
            bg_color = "#4CAF50"
            icon = "✓"
        elif seq == current_station:
            status = "active"
            bg_color = "#FF9800"
            icon = "⚙️"
        else:
            status = "pending"
            bg_color = "#E0E0E0"
            icon = str(seq)

        station_html += f"""
        <div style="
            display: inline-block;
            width: 11%;
            text-align: center;
            margin: 0 0.5%;
        ">
            <div style="
                background: {bg_color};
                color: {'white' if status != 'pending' else '#666'};
                border-radius: 50%;
                width: 45px;
                height: 45px;
                line-height: 45px;
                margin: 0 auto;
                font-weight: bold;
                font-size: 1.2em;
                box-shadow: {'0 4px 8px rgba(0,0,0,0.2)' if status == 'active' else 'none'};
                {'animation: pulse 1s infinite;' if status == 'active' else ''}
            ">{icon}</div>
            <div style="
                margin-top: 5px;
                font-size: 0.7em;
                color: #333;
            ">{station['name']}</div>
            <div style="
                font-size: 0.6em;
                color: #666;
            ">{station['cycle_time_min']} min</div>
        </div>
        """

    # Add connecting lines
    st.markdown(f"""
    <style>
    @keyframes pulse {{
        0% {{ transform: scale(1); }}
        50% {{ transform: scale(1.1); }}
        100% {{ transform: scale(1); }}
    }}
    </style>
    <div style="
        background: #f5f5f5;
        border-radius: 10px;
        padding: 20px 10px;
        overflow-x: auto;
        white-space: nowrap;
    ">
        <div style="
            display: flex;
            align-items: center;
            justify-content: space-between;
            position: relative;
        ">
            <!-- Progress line -->
            <div style="
                position: absolute;
                top: 22px;
                left: 5%;
                right: 5%;
                height: 4px;
                background: #E0E0E0;
                z-index: 0;
            "></div>
            <div style="
                position: absolute;
                top: 22px;
                left: 5%;
                width: {max(0, (current_station - 1) / 8 * 90)}%;
                height: 4px;
                background: #4CAF50;
                z-index: 1;
            "></div>
            {station_html}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Progress metrics
    if current_station > 0:
        progress_pct = (current_station / len(stations)) * 100
        completed = current_station - 1
        remaining = len(stations) - current_station

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Completed Stations", f"{completed}/8", f"{progress_pct:.0f}% done")
        with col2:
            st.metric("Current Station", STATIONS[list(STATIONS.keys())[current_station - 1]]["name"])
        with col3:
            st.metric("Remaining", remaining)


def render_assembly_timeline(assemblies: List[Dict[str, Any]]):
    """Render a timeline of assembly events"""
    st.markdown("### 📅 Assembly Timeline")

    if not assemblies:
        st.info("No assembly events yet")
        return

    for assembly in assemblies:
        status_color = {
            "COMPLETED": "#4CAF50",
            "IN_PROGRESS": "#FF9800",
            "PENDING": "#9E9E9E"
        }.get(assembly.get("result", "PENDING"), "#9E9E9E")

        status_icon = {
            "COMPLETED": "✓",
            "IN_PROGRESS": "⚙️",
            "PENDING": "○"
        }.get(assembly.get("result", "PENDING"), "○")

        st.markdown(f"""
        <div style="
            display: flex;
            align-items: center;
            padding: 10px;
            border-left: 3px solid {status_color};
            margin: 5px 0;
            background: #f9f9f9;
            border-radius: 0 5px 5px 0;
        ">
            <span style="
                background: {status_color};
                color: white;
                width: 25px;
                height: 25px;
                line-height: 25px;
                text-align: center;
                border-radius: 50%;
                margin-right: 10px;
            ">{status_icon}</span>
            <div>
                <strong>{assembly.get('station_name', 'Station')}</strong>
                <span style="color: #666; font-size: 0.9em;">
                    - {assembly.get('result', 'PENDING')}
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)


def render_station_detail(station_code: str, is_active: bool = False):
    """Render detailed view of a single station"""
    station = STATIONS.get(station_code, {})

    bg_color = "#FF9800" if is_active else "#f5f5f5"
    text_color = "white" if is_active else "#333"

    st.markdown(f"""
    <div style="
        background: {bg_color};
        color: {text_color};
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
    ">
        <h4 style="margin: 0;">{station.get('name', 'Station')}</h4>
        <p style="margin: 5px 0 0 0; font-size: 0.9em; opacity: 0.9;">
            {station.get('description', '')}
        </p>
        <div style="margin-top: 10px; display: flex; gap: 15px;">
            <span>⏱️ {station.get('cycle_time_min', 0)} min</span>
            <span>🔧 {station.get('parts_count', 0)} parts</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
