"""Playback controls component for demo mode"""
import streamlit as st
from app.demo.steps import get_total_steps


def render_playback_controls(
    current_step: int,
    is_playing: bool,
    speed: float,
    on_prev: callable,
    on_play_pause: callable,
    on_next: callable,
    on_speed_change: callable,
    on_step_jump: callable
):
    """Render the playback control bar"""

    total_steps = get_total_steps()
    progress = current_step / total_steps

    # Progress bar
    st.progress(progress, text=f"Step {current_step} of {total_steps}")

    # Control buttons
    col1, col2, col3, col4, col5, col6, col7 = st.columns([1, 1, 1, 2, 1, 1, 1])

    with col1:
        if st.button("⏮️", help="Restart", key="btn_restart"):
            on_step_jump(1)

    with col2:
        if st.button("⏪", help="Previous", key="btn_prev", disabled=current_step <= 1):
            on_prev()

    with col3:
        play_icon = "⏸️" if is_playing else "▶️"
        play_label = "Pause" if is_playing else "Play"
        if st.button(play_icon, help=play_label, key="btn_play"):
            on_play_pause()

    with col4:
        # Step selector
        step = st.select_slider(
            "Jump to step",
            options=list(range(1, total_steps + 1)),
            value=current_step,
            key="step_slider",
            label_visibility="collapsed"
        )
        if step != current_step:
            on_step_jump(step)

    with col5:
        if st.button("⏩", help="Next", key="btn_next", disabled=current_step >= total_steps):
            on_next()

    with col6:
        if st.button("⏭️", help="Last", key="btn_last"):
            on_step_jump(total_steps)

    with col7:
        # Speed control
        new_speed = st.select_slider(
            "Speed",
            options=[0.5, 1.0, 1.5, 2.0, 3.0],
            value=speed,
            format_func=lambda x: f"{x}x",
            key="speed_slider",
            label_visibility="collapsed"
        )
        if new_speed != speed:
            on_speed_change(new_speed)

    # Keyboard shortcuts hint
    st.caption("⌨️ Space: Play/Pause | ←/→: Prev/Next | R: Restart | 1-9: Jump to step")


def render_compact_controls(
    current_step: int,
    is_playing: bool,
    on_prev: callable,
    on_play_pause: callable,
    on_next: callable
):
    """Render compact playback controls"""
    total_steps = get_total_steps()

    cols = st.columns([1, 1, 1, 3])

    with cols[0]:
        if st.button("⏪", key="compact_prev", disabled=current_step <= 1):
            on_prev()

    with cols[1]:
        icon = "⏸️" if is_playing else "▶️"
        if st.button(icon, key="compact_play"):
            on_play_pause()

    with cols[2]:
        if st.button("⏩", key="compact_next", disabled=current_step >= total_steps):
            on_next()

    with cols[3]:
        st.caption(f"Step {current_step}/{total_steps}")
