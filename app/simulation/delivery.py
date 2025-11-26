"""Delivery simulation for AutoVault"""
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
import random
from app.simulation.generator import DataGenerator
from app.data.models import Delivery


class DeliverySimulator:
    """Simulates the delivery process"""

    CARRIERS = [
        "AutoVault Express",
        "Premium Auto Transport",
        "Nationwide Vehicle Shipping",
        "Express Auto Delivery"
    ]

    def __init__(self):
        self.deliveries: Dict[str, Delivery] = {}  # delivery_lk -> Delivery

    def create_delivery(
        self,
        vehicle_hk: str,
        customer_hk: str,
        carrier: Optional[str] = None
    ) -> Delivery:
        """Create a new delivery"""
        if carrier is None:
            carrier = random.choice(self.CARRIERS)

        delivery = Delivery(
            vehicle_hk=vehicle_hk,
            customer_hk=customer_hk,
            carrier=carrier,
            tracking_number=DataGenerator.generate_tracking_number()
        )

        self.deliveries[delivery.delivery_lk] = delivery
        return delivery

    def ship_delivery(self, delivery_lk: str) -> Optional[Delivery]:
        """Mark a delivery as shipped"""
        delivery = self.deliveries.get(delivery_lk)
        if delivery:
            delivery.shipped_at = datetime.now()
            delivery.load_dts = datetime.now()
        return delivery

    def confirm_delivery(
        self,
        delivery_lk: str,
        signature: str
    ) -> Optional[Delivery]:
        """Confirm delivery with signature"""
        delivery = self.deliveries.get(delivery_lk)
        if delivery:
            delivery.delivered_at = datetime.now()
            delivery.signature = signature
            delivery.load_dts = datetime.now()
        return delivery

    def get_delivery(self, delivery_lk: str) -> Optional[Delivery]:
        """Get a delivery by ID"""
        return self.deliveries.get(delivery_lk)

    def get_delivery_by_vehicle(self, vehicle_hk: str) -> Optional[Delivery]:
        """Get delivery for a vehicle"""
        for delivery in self.deliveries.values():
            if delivery.vehicle_hk == vehicle_hk:
                return delivery
        return None

    def get_pending_deliveries(self) -> List[Delivery]:
        """Get all pending (not yet delivered) deliveries"""
        return [
            d for d in self.deliveries.values()
            if d.delivered_at is None
        ]

    def get_completed_deliveries(self) -> List[Delivery]:
        """Get all completed deliveries"""
        return [
            d for d in self.deliveries.values()
            if d.delivered_at is not None
        ]

    def simulate_delivery_timeline(
        self,
        vehicle_hk: str,
        customer_hk: str,
        customer_name: str
    ) -> Delivery:
        """Simulate a complete delivery from ship to delivery"""
        delivery = self.create_delivery(vehicle_hk, customer_hk)

        # Ship immediately
        delivery.shipped_at = datetime.now() - timedelta(days=2)

        # Deliver after transit time
        delivery.delivered_at = datetime.now()
        delivery.signature = customer_name

        self.deliveries[delivery.delivery_lk] = delivery
        return delivery

    def get_delivery_count(self) -> int:
        """Get total delivery count"""
        return len(self.deliveries)

    def get_delivery_stats(self) -> Dict[str, int]:
        """Get delivery statistics"""
        pending = len(self.get_pending_deliveries())
        completed = len(self.get_completed_deliveries())

        return {
            "pending": pending,
            "completed": completed,
            "total": pending + completed
        }
