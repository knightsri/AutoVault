"""Demo module for AutoVault"""
# Lazy imports to avoid streamlit dependency when not needed
def get_demo_engine():
    from .engine import DemoEngine
    return DemoEngine

def get_demo_steps():
    from .steps import DEMO_STEPS
    return DEMO_STEPS
