"""Tests for simulation modules"""
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from app.simulation.generator import DataGenerator
from app.simulation.customer import CustomerSimulator
from app.simulation.vehicle import VehicleSimulator
from app.config import VEHICLE_MODELS, COLORS, OPTIONS


class TestDataGenerator:
    def test_generate_customer_id(self):
        """Test customer ID generation"""
        cid = DataGenerator.generate_customer_id()
        assert cid.startswith("CUST-")
        assert len(cid) > 10

    def test_generate_name(self):
        """Test name generation"""
        first, last = DataGenerator.generate_name()
        assert len(first) > 0
        assert len(last) > 0
        assert first[0].isupper()
        assert last[0].isupper()

    def test_generate_email(self):
        """Test email generation"""
        email = DataGenerator.generate_email("John", "Doe")
        assert "@" in email
        assert "john" in email.lower()
        assert "doe" in email.lower()

    def test_generate_phone(self):
        """Test phone generation"""
        phone = DataGenerator.generate_phone()
        assert phone.startswith("+1-")
        assert len(phone) == 14

    def test_generate_vin(self):
        """Test VIN generation"""
        vin = DataGenerator.generate_vin()
        assert len(vin) == 17
        assert vin.startswith("1AV")
        # VIN should not contain I, O, Q
        assert "I" not in vin
        assert "O" not in vin
        assert "Q" not in vin

    def test_generate_order_number(self):
        """Test order number generation"""
        order_num = DataGenerator.generate_order_number()
        assert order_num.startswith("ORD-")

    def test_generate_tracking_number(self):
        """Test tracking number generation"""
        tracking = DataGenerator.generate_tracking_number()
        assert "-" in tracking
        assert "2025" in tracking

    def test_generate_customer_complete(self):
        """Test complete customer generation"""
        customer = DataGenerator.generate_customer()
        assert "customer_id" in customer
        assert "first_name" in customer
        assert "last_name" in customer
        assert "email" in customer
        assert "customer_hk" in customer

    def test_generate_random_config(self):
        """Test random vehicle config generation"""
        config = DataGenerator.generate_random_config()
        assert config["model"] in VEHICLE_MODELS
        assert config["color"] in COLORS
        assert isinstance(config["options"], list)

    def test_calculate_price(self):
        """Test price calculation"""
        price = DataGenerator.calculate_price("SEDAN_STD", "BLK", [])
        assert price == 32000

        price_with_color = DataGenerator.calculate_price("SEDAN_STD", "RED", [])
        assert price_with_color == 32800

        price_with_options = DataGenerator.calculate_price("SEDAN_STD", "BLK", ["TECH"])
        assert price_with_options == 35200


class TestCustomerSimulator:
    def test_create_customer_random(self):
        """Test creating random customer"""
        sim = CustomerSimulator()
        customer = sim.create_customer()
        assert customer.customer_id is not None
        assert customer.first_name is not None

    def test_create_customer_with_details(self):
        """Test creating customer with specific details"""
        sim = CustomerSimulator()
        customer = sim.create_customer(
            first_name="Test",
            last_name="User",
            email="test@example.com"
        )
        assert customer.first_name == "Test"
        assert customer.last_name == "User"
        assert customer.email == "test@example.com"

    def test_get_customer(self):
        """Test getting customer by ID"""
        sim = CustomerSimulator()
        customer = sim.create_customer()
        retrieved = sim.get_customer(customer.customer_id)
        assert retrieved is not None
        assert retrieved.customer_id == customer.customer_id

    def test_create_demo_customer(self):
        """Test creating demo customer (Sarah Chen)"""
        sim = CustomerSimulator()
        customer = sim.create_demo_customer()
        assert customer.first_name == "Sarah"
        assert customer.last_name == "Chen"


class TestVehicleSimulator:
    def test_configure_vehicle(self):
        """Test vehicle configuration"""
        sim = VehicleSimulator()
        config = sim.configure_vehicle("SUV_LUX", "BLU", ["TECH", "LEATH"])

        assert config.model_code == "SUV_LUX"
        assert config.color_code == "BLU"
        assert config.base_price == 62000
        assert config.color_upcharge == 800
        assert config.options_price == 5600
        assert config.total_price == 68400

    def test_create_vehicle(self):
        """Test vehicle creation from config"""
        sim = VehicleSimulator()
        config = sim.configure_vehicle("SEDAN_STD", "BLK", [])
        vehicle = sim.create_vehicle(config)

        assert len(vehicle.vin) == 17
        assert vehicle.model_code == "SEDAN_STD"
        assert vehicle.status == "ORDERED"

    def test_update_status(self):
        """Test vehicle status update"""
        sim = VehicleSimulator()
        config = sim.configure_vehicle("SEDAN_STD", "BLK", [])
        vehicle = sim.create_vehicle(config)

        updated = sim.update_status(vehicle.vin, "IN_PRODUCTION")
        assert updated.status == "IN_PRODUCTION"

    def test_calculate_bom_parts(self):
        """Test BOM parts calculation"""
        sim = VehicleSimulator()
        config = sim.configure_vehicle("SEDAN_STD", "BLK", [])
        vehicle = sim.create_vehicle(config)

        parts = sim.calculate_bom_parts(vehicle)
        assert parts == 60  # Base parts

        # With options
        config2 = sim.configure_vehicle("SEDAN_STD", "BLK", ["TECH", "SAFE"])
        vehicle2 = sim.create_vehicle(config2)
        parts2 = sim.calculate_bom_parts(vehicle2)
        assert parts2 == 60 + 6 + 7  # Base + TECH + SAFE


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
