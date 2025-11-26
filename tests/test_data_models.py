"""Tests for data models"""
import pytest
from datetime import datetime, date
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from app.data.models import (
    Customer, Vehicle, Order, Part, Supplier, Station,
    Assembly, Delivery, BillOfMaterials, VehicleConfig,
    generate_hash_key
)


class TestHashKey:
    def test_generate_hash_key_single(self):
        """Test hash key generation with single value"""
        hk = generate_hash_key("test")
        assert len(hk) == 32
        assert hk.isalnum()

    def test_generate_hash_key_multiple(self):
        """Test hash key generation with multiple values"""
        hk = generate_hash_key("part1", "part2", "part3")
        assert len(hk) == 32

    def test_generate_hash_key_consistent(self):
        """Test hash key is consistent for same input"""
        hk1 = generate_hash_key("test", "123")
        hk2 = generate_hash_key("test", "123")
        assert hk1 == hk2

    def test_generate_hash_key_different(self):
        """Test different inputs produce different keys"""
        hk1 = generate_hash_key("test1")
        hk2 = generate_hash_key("test2")
        assert hk1 != hk2


class TestCustomer:
    def test_customer_creation(self):
        """Test customer creation with required fields"""
        customer = Customer(
            customer_id="CUST-001",
            first_name="John",
            last_name="Doe",
            email="john@example.com",
            phone="555-1234",
            address="123 Main St"
        )
        assert customer.customer_id == "CUST-001"
        assert customer.first_name == "John"
        assert customer.customer_hk is not None
        assert len(customer.customer_hk) == 32

    def test_customer_hash_key_auto_generated(self):
        """Test customer hash key is auto-generated"""
        customer = Customer(
            customer_id="CUST-002",
            first_name="Jane",
            last_name="Doe",
            email="jane@example.com",
            phone="555-5678",
            address="456 Oak Ave"
        )
        expected_hk = generate_hash_key("CUST-002")
        assert customer.customer_hk == expected_hk


class TestVehicle:
    def test_vehicle_creation(self):
        """Test vehicle creation"""
        vehicle = Vehicle(
            vin="1AV123456789ABCDE",
            model_code="SUV_LUX",
            model_name="Luxury SUV",
            color_code="BLU",
            color_name="Ocean Blue",
            options=["TECH", "LEATH"]
        )
        assert vehicle.vin == "1AV123456789ABCDE"
        assert vehicle.status == "CONFIGURED"
        assert len(vehicle.options) == 2

    def test_vehicle_hash_key_from_vin(self):
        """Test vehicle hash key is derived from VIN"""
        vehicle = Vehicle(
            vin="1AVTEST123456789",
            model_code="SEDAN_STD",
            model_name="Standard Sedan",
            color_code="BLK",
            color_name="Obsidian Black"
        )
        expected_hk = generate_hash_key("1AVTEST123456789")
        assert vehicle.vehicle_hk == expected_hk

    def test_vehicle_config_hash(self):
        """Test vehicle config hash is generated"""
        vehicle = Vehicle(
            vin="1AV123456789ABCDE",
            model_code="SUV_LUX",
            model_name="Luxury SUV",
            color_code="BLU",
            color_name="Ocean Blue",
            options=["TECH"]
        )
        assert vehicle.config_hash is not None
        assert len(vehicle.config_hash) == 32


class TestOrder:
    def test_order_creation(self):
        """Test order creation"""
        order = Order(
            order_number="ORD-2025-001",
            customer_id="CUST-001",
            vin="1AV123456789ABCDE",
            total_price=67400.00
        )
        assert order.order_number == "ORD-2025-001"
        assert order.status == "PENDING"
        assert order.total_price == 67400.00

    def test_order_with_dates(self):
        """Test order with delivery dates"""
        order = Order(
            order_number="ORD-2025-002",
            customer_id="CUST-001",
            vin="1AV123456789ABCDE",
            total_price=50000.00,
            estimated_delivery=date(2025, 2, 1)
        )
        assert order.estimated_delivery == date(2025, 2, 1)
        assert order.actual_delivery is None


class TestVehicleConfig:
    def test_config_total_price(self):
        """Test vehicle config total price calculation"""
        config = VehicleConfig(
            model_code="SUV_LUX",
            model_name="Luxury SUV",
            color_code="BLU",
            color_name="Ocean Blue",
            base_price=62000,
            color_upcharge=800,
            options_price=5600
        )
        assert config.total_price == 68400


class TestAssembly:
    def test_assembly_creation(self):
        """Test assembly creation"""
        assembly = Assembly(
            vehicle_hk="abc123",
            station_hk="def456"
        )
        assert assembly.result == "PENDING"
        assert assembly.assembly_lk is not None

    def test_assembly_with_details(self):
        """Test assembly with all details"""
        now = datetime.now()
        assembly = Assembly(
            vehicle_hk="abc123",
            station_hk="def456",
            start_time=now,
            result="IN_PROGRESS",
            worker_id="WRK-001"
        )
        assert assembly.start_time == now
        assert assembly.result == "IN_PROGRESS"


class TestDelivery:
    def test_delivery_creation(self):
        """Test delivery creation"""
        delivery = Delivery(
            vehicle_hk="abc123",
            customer_hk="xyz789"
        )
        assert delivery.delivery_lk is not None
        assert delivery.carrier is None

    def test_delivery_with_tracking(self):
        """Test delivery with tracking info"""
        delivery = Delivery(
            vehicle_hk="abc123",
            customer_hk="xyz789",
            carrier="AutoVault Express",
            tracking_number="AVX-2025-12345"
        )
        assert delivery.carrier == "AutoVault Express"
        assert delivery.tracking_number == "AVX-2025-12345"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
