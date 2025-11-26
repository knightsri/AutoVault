"""Narrator panel component for AutoVault"""
import streamlit as st
from app.demo.steps import DemoStep


def render_narrator(step: DemoStep):
    """Render the narrator panel with story and insight"""
    st.markdown("""
    <style>
    .narrator-panel {
        background: linear-gradient(135deg, #f5f7fa 0%, #e4e8eb 100%);
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
    }
    .story-section {
        background: white;
        border-radius: 8px;
        padding: 15px;
        margin-bottom: 15px;
        border-left: 4px solid #1E88E5;
    }
    .insight-section {
        background: #FFF8E1;
        border-radius: 8px;
        padding: 15px;
        border-left: 4px solid #FFA000;
    }
    .section-icon {
        font-size: 1.2em;
        margin-right: 8px;
    }
    .section-title {
        font-weight: bold;
        color: #333;
        margin-bottom: 8px;
    }
    .narration-text {
        font-size: 1.1em;
        line-height: 1.6;
        color: #333;
    }
    .insight-text {
        font-size: 0.95em;
        line-height: 1.5;
        color: #5D4037;
    }
    </style>
    """, unsafe_allow_html=True)

    # Scene header
    st.markdown(f"""
    <div style="text-align: center; margin-bottom: 15px;">
        <span style="
            background: #1E88E5;
            color: white;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.9em;
        ">Step {step.step_number}: {step.scene}</span>
    </div>
    """, unsafe_allow_html=True)

    # Story section
    st.markdown(f"""
    <div class="story-section">
        <div class="section-title">
            <span class="section-icon">📖</span>The Story
        </div>
        <div class="narration-text">{step.narration}</div>
    </div>
    """, unsafe_allow_html=True)

    # Data Vault insight section
    st.markdown(f"""
    <div class="insight-section">
        <div class="section-title">
            <span class="section-icon">🔍</span>Data Vault Insight
        </div>
        <div class="insight-text">{step.dv_insight}</div>
    </div>
    """, unsafe_allow_html=True)

    # Data changes indicator
    if step.data_changes:
        changes_str = ", ".join(step.data_changes)
        st.markdown(f"""
        <div style="
            margin-top: 15px;
            padding: 10px;
            background: #E8F5E9;
            border-radius: 5px;
            font-size: 0.85em;
        ">
            <strong>📊 Tables Updated:</strong> {changes_str}
        </div>
        """, unsafe_allow_html=True)


def render_mini_narrator(narration: str, insight: str):
    """Render a compact narrator for production mode"""
    with st.expander("ℹ️ What's happening?", expanded=False):
        st.info(narration)
        st.warning(f"**Data Vault:** {insight}")
