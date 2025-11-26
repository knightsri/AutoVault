"""Vehicle simulation for AutoVault"""
from datetime import datetime
from typing import Dict, Any, List, Optional
from app.simulation.generator import DataGenerator
from app.data.models import Vehicle, VehicleConfig
from app.config import VEHICLE_MODELS, COLORS, OPTIONS


class VehicleSimulator:
    """Simulates vehicle configuration and lifecycle"""

    def __init__(self):
        self.vehicles: Dict[str, Vehicle] = {}

    def configure_vehicle(
        self,
        model_code: str,
        color_code: str,
        options: List[str] = None
    ) -> VehicleConfig:
        """Create a vehicle configuration (before order)"""
        if options is None:
            options = []

        model = VEHICLE_MODELS[model_code]
        color = COLORS[color_code]

        base_price = model["base_price"]
        color_upcharge = color["upcharge"]
        options_price = sum(OPTIONS[opt]["price"] for opt in options)

        return VehicleConfig(
            model_code=model_code,
            model_name=model["name"],
            color_code=color_code,
            color_name=color["name"],
            options=options,
            base_price=base_price,
            color_upcharge=color_upcharge,
            options_price=options_price
        )

    def create_vehicle(self, config: VehicleConfig) -> Vehicle:
        """Create a vehicle from configuration"""
        vin = DataGenerator.generate_vin()

        vehicle = Vehicle(
            vin=vin,
            model_code=config.model_code,
            model_name=config.model_name,
            color_code=config.color_code,
            color_name=config.color_name,
            options=config.options,
            status="ORDERED"
        )

        self.vehicles[vin] = vehicle
        return vehicle

    def get_vehicle(self, vin: str) -> Optional[Vehicle]:
        """Get a vehicle by VIN"""
        return self.vehicles.get(vin)

    def update_status(self, vin: str, status: str) -> Optional[Vehicle]:
        """Update vehicle status (creates new satellite record in DV)"""
        vehicle = self.vehicles.get(vin)
        if vehicle:
            vehicle.status = status
            vehicle.load_dts = datetime.now()
        return vehicle

    def get_all_vehicles(self) -> List[Vehicle]:
        """Get all vehicles"""
        return list(self.vehicles.values())

    def get_vehicles_by_status(self, status: str) -> List[Vehicle]:
        """Get vehicles by status"""
        return [v for v in self.vehicles.values() if v.status == status]

    def get_vehicle_count(self) -> int:
        """Get total vehicle count"""
        return len(self.vehicles)

    def calculate_bom_parts(self, vehicle: Vehicle) -> int:
        """Calculate number of parts needed for a vehicle"""
        # Base parts per vehicle
        base_parts = 60

        # Additional parts per option
        option_parts = {
            "PERF": 8,
            "TECH": 6,
            "SAFE": 7,
            "LEATH": 5,
            "PANO": 3,
            "TOW": 4
        }

        total = base_parts
        for opt in vehicle.options:
            total += option_parts.get(opt, 0)

        return total
