"""Tests for demo steps (engine requires streamlit)"""
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from app.demo.steps import DEMO_STEPS, DemoStep, get_step, get_total_steps, get_step_progress


class TestDemoSteps:
    def test_total_steps(self):
        """Test total number of steps is 16"""
        assert get_total_steps() == 16
        assert len(DEMO_STEPS) == 16

    def test_step_numbering(self):
        """Test steps are numbered 1-16"""
        for i, step in enumerate(DEMO_STEPS):
            assert step.step_number == i + 1

    def test_get_step(self):
        """Test getting step by number"""
        step = get_step(1)
        assert step.step_number == 1
        assert step.scene == "Intro"

        step = get_step(16)
        assert step.step_number == 16
        assert step.scene == "Confirmed"

    def test_get_step_invalid(self):
        """Test getting invalid step returns first step"""
        step = get_step(0)
        assert step.step_number == 1

        step = get_step(99)
        assert step.step_number == 1

    def test_step_has_required_fields(self):
        """Test all steps have required fields"""
        for step in DEMO_STEPS:
            assert step.step_number > 0
            assert len(step.scene) > 0
            assert step.duration_sec > 0
            assert len(step.narration) > 0
            assert len(step.dv_insight) > 0
            assert len(step.visualization) > 0
            assert isinstance(step.data_changes, list)

    def test_step_durations(self):
        """Test step durations are reasonable"""
        for step in DEMO_STEPS:
            assert 5 <= step.duration_sec <= 10

    def test_step_progress(self):
        """Test step progress calculation"""
        assert get_step_progress(1) == pytest.approx(6.25, 0.1)
        assert get_step_progress(8) == pytest.approx(50.0, 0.1)
        assert get_step_progress(16) == pytest.approx(100.0, 0.1)

    def test_key_steps_exist(self):
        """Test key demo steps exist"""
        scenes = [step.scene for step in DEMO_STEPS]

        assert "Intro" in scenes
        assert "Customer Arrives" in scenes
        assert "Place Order" in scenes
        assert "BOM Explosion" in scenes
        assert "Quality Check" in scenes
        assert "Confirmed" in scenes

    def test_data_changes_at_order(self):
        """Test Place Order step creates multiple records"""
        order_step = get_step(7)  # Place Order
        assert len(order_step.data_changes) >= 5
        assert "HUB_VEHICLE" in order_step.data_changes
        assert "HUB_ORDER" in order_step.data_changes
        assert "LINK_ORDER" in order_step.data_changes


class TestDemoStepDataclass:
    def test_step_creation(self):
        """Test creating a DemoStep"""
        step = DemoStep(
            step_number=1,
            scene="Test",
            duration_sec=5,
            narration="Test narration",
            dv_insight="Test insight",
            visualization="test",
            data_changes=["TABLE1"]
        )
        assert step.step_number == 1
        assert step.scene == "Test"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
