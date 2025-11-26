"""Demo engine for AutoVault - manages demo state and step execution"""
import streamlit as st
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List
import time
import random
import string

from app.demo.steps import DEMO_STEPS, DemoStep, get_step, get_total_steps
from app.config import (
    VEHICLE_MODELS, COLORS, OPTIONS, STATIONS,
    DEMO_CUSTOMER, DEMO_CONFIG, PARTS
)
from app.data.models import (
    Customer, Vehicle, Order, Assembly, Delivery,
    generate_hash_key
)


class DemoEngine:
    """Manages the demo mode state and step execution"""

    def __init__(self):
        """Initialize the demo engine"""
        self._init_session_state()

    def _init_session_state(self):
        """Initialize session state variables"""
        if "demo_step" not in st.session_state:
            st.session_state.demo_step = 1
        if "demo_playing" not in st.session_state:
            st.session_state.demo_playing = False
        if "demo_speed" not in st.session_state:
            st.session_state.demo_speed = 1.0
        if "demo_loop" not in st.session_state:
            st.session_state.demo_loop = False
        if "demo_customer" not in st.session_state:
            st.session_state.demo_customer = None
        if "demo_vehicle" not in st.session_state:
            st.session_state.demo_vehicle = None
        if "demo_order" not in st.session_state:
            st.session_state.demo_order = None
        if "demo_assemblies" not in st.session_state:
            st.session_state.demo_assemblies = []
        if "demo_delivery" not in st.session_state:
            st.session_state.demo_delivery = None
        if "demo_current_station" not in st.session_state:
            st.session_state.demo_current_station = 0
        if "demo_record_counts" not in st.session_state:
            st.session_state.demo_record_counts = self._init_record_counts()
        if "demo_last_update" not in st.session_state:
            st.session_state.demo_last_update = datetime.now()
        if "demo_config" not in st.session_state:
            st.session_state.demo_config = {
                "model": None,
                "color": None,
                "options": []
            }

    def _init_record_counts(self) -> Dict[str, int]:
        """Initialize record counts for all tables"""
        return {
            "HUB_CUSTOMER": 0,
            "HUB_VEHICLE": 0,
            "HUB_ORDER": 0,
            "HUB_PART": 20,  # Pre-seeded
            "HUB_SUPPLIER": 6,  # Pre-seeded
            "HUB_STATION": 8,  # Pre-seeded
            "LINK_ORDER": 0,
            "LINK_BOM": 0,
            "LINK_PART_SUPPLIER": 20,  # Pre-seeded
            "LINK_ASSEMBLY": 0,
            "LINK_DELIVERY": 0,
            "SAT_CUSTOMER": 0,
            "SAT_VEHICLE": 0,
            "SAT_ORDER": 0,
            "SAT_PART": 20,  # Pre-seeded
            "SAT_SUPPLIER": 6,  # Pre-seeded
            "SAT_STATION": 8,  # Pre-seeded
            "SAT_LINK_ASSEMBLY": 0,
            "SAT_LINK_DELIVERY": 0,
            "SAT_LINK_BOM": 0,
        }

    def reset(self):
        """Reset the demo to initial state"""
        st.session_state.demo_step = 1
        st.session_state.demo_playing = False
        st.session_state.demo_customer = None
        st.session_state.demo_vehicle = None
        st.session_state.demo_order = None
        st.session_state.demo_assemblies = []
        st.session_state.demo_delivery = None
        st.session_state.demo_current_station = 0
        st.session_state.demo_record_counts = self._init_record_counts()
        st.session_state.demo_config = {"model": None, "color": None, "options": []}

    def get_current_step(self) -> DemoStep:
        """Get the current demo step"""
        return get_step(st.session_state.demo_step)

    def next_step(self):
        """Advance to the next step"""
        if st.session_state.demo_step < get_total_steps():
            st.session_state.demo_step += 1
            self._execute_step_logic()
        elif st.session_state.demo_loop:
            self.reset()
            st.session_state.demo_step = 1
            self._execute_step_logic()

    def prev_step(self):
        """Go back to the previous step"""
        if st.session_state.demo_step > 1:
            st.session_state.demo_step -= 1

    def go_to_step(self, step_number: int):
        """Jump to a specific step"""
        if 1 <= step_number <= get_total_steps():
            # Reset if going backwards
            if step_number < st.session_state.demo_step:
                self.reset()
            # Execute all steps up to target
            for s in range(1, step_number + 1):
                st.session_state.demo_step = s
                self._execute_step_logic()

    def play(self):
        """Start auto-play"""
        st.session_state.demo_playing = True

    def pause(self):
        """Pause auto-play"""
        st.session_state.demo_playing = False

    def toggle_play(self):
        """Toggle play/pause"""
        st.session_state.demo_playing = not st.session_state.demo_playing

    def set_speed(self, speed: float):
        """Set playback speed"""
        st.session_state.demo_speed = max(0.5, min(3.0, speed))

    def _generate_vin(self) -> str:
        """Generate a random VIN"""
        chars = string.ascii_uppercase + string.digits
        # Remove confusing characters I, O, Q
        chars = chars.replace('I', '').replace('O', '').replace('Q', '')
        return '1AV' + ''.join(random.choices(chars, k=14))

    def _generate_order_number(self) -> str:
        """Generate an order number"""
        return f"ORD-2025-{random.randint(10000, 99999)}"

    def _execute_step_logic(self):
        """Execute the business logic for the current step"""
        step = self.get_current_step()
        counts = st.session_state.demo_record_counts

        if step.step_number == 2:
            # Customer arrives - create customer
            st.session_state.demo_customer = Customer(**DEMO_CUSTOMER)
            counts["HUB_CUSTOMER"] += 1
            counts["SAT_CUSTOMER"] += 1

        elif step.step_number == 3:
            # Select model
            model_code = DEMO_CONFIG["model"]
            model = VEHICLE_MODELS[model_code]
            st.session_state.demo_config["model"] = {
                "code": model_code,
                "name": model["name"],
                "base_price": model["base_price"]
            }

        elif step.step_number == 4:
            # Select color
            color_code = DEMO_CONFIG["color"]
            color = COLORS[color_code]
            st.session_state.demo_config["color"] = {
                "code": color_code,
                "name": color["name"],
                "upcharge": color["upcharge"]
            }

        elif step.step_number == 5:
            # Add options
            selected_options = []
            for opt_code in DEMO_CONFIG["options"]:
                opt = OPTIONS[opt_code]
                selected_options.append({
                    "code": opt_code,
                    "name": opt["name"],
                    "price": opt["price"]
                })
            st.session_state.demo_config["options"] = selected_options

        elif step.step_number == 7:
            # Place order - create vehicle and order
            config = st.session_state.demo_config
            vin = self._generate_vin()

            # Calculate total price
            total = config["model"]["base_price"]
            total += config["color"]["upcharge"]
            for opt in config["options"]:
                total += opt["price"]

            # Create vehicle
            st.session_state.demo_vehicle = Vehicle(
                vin=vin,
                model_code=config["model"]["code"],
                model_name=config["model"]["name"],
                color_code=config["color"]["code"],
                color_name=config["color"]["name"],
                options=[opt["code"] for opt in config["options"]],
                status="ORDERED"
            )

            # Create order
            order_num = self._generate_order_number()
            build_days = VEHICLE_MODELS[config["model"]["code"]]["build_time_days"]
            st.session_state.demo_order = Order(
                order_number=order_num,
                customer_id=st.session_state.demo_customer.customer_id,
                vin=vin,
                status="CONFIRMED",
                total_price=total,
                estimated_delivery=(datetime.now() + timedelta(days=build_days)).date()
            )

            counts["HUB_VEHICLE"] += 1
            counts["HUB_ORDER"] += 1
            counts["SAT_VEHICLE"] += 1
            counts["SAT_ORDER"] += 1
            counts["LINK_ORDER"] += 1

        elif step.step_number == 8:
            # BOM explosion
            # Simulate adding parts for the vehicle
            num_parts = 87  # As mentioned in narration
            counts["LINK_BOM"] += num_parts
            counts["SAT_LINK_BOM"] += num_parts

        elif step.step_number == 9:
            # Build starts - first station
            st.session_state.demo_current_station = 1
            vehicle = st.session_state.demo_vehicle
            station_code = "CHASSIS"
            station = STATIONS[station_code]

            assembly = Assembly(
                vehicle_hk=vehicle.vehicle_hk,
                station_hk=generate_hash_key(station_code),
                start_time=datetime.now(),
                result="IN_PROGRESS",
                worker_id=f"WRK-{random.randint(100, 999)}"
            )
            st.session_state.demo_assemblies.append(assembly)

            # Update vehicle status
            vehicle.status = "IN_PRODUCTION"

            counts["LINK_ASSEMBLY"] += 1
            counts["SAT_LINK_ASSEMBLY"] += 1
            counts["SAT_VEHICLE"] += 1

        elif step.step_number == 10:
            # Assembly progress - complete stations 1-3, start 4
            vehicle = st.session_state.demo_vehicle
            station_list = list(STATIONS.keys())

            # Complete first 3 stations
            for i, assembly in enumerate(st.session_state.demo_assemblies):
                if assembly.result == "IN_PROGRESS":
                    assembly.end_time = datetime.now()
                    assembly.result = "COMPLETED"

            # Add stations 2, 3, 4 (POWER, BODY, PAINT starting)
            for idx in range(1, 4):
                station_code = station_list[idx]
                result = "COMPLETED" if idx < 3 else "IN_PROGRESS"
                assembly = Assembly(
                    vehicle_hk=vehicle.vehicle_hk,
                    station_hk=generate_hash_key(station_code),
                    start_time=datetime.now() - timedelta(minutes=30*(3-idx)),
                    end_time=datetime.now() if result == "COMPLETED" else None,
                    result=result,
                    worker_id=f"WRK-{random.randint(100, 999)}"
                )
                st.session_state.demo_assemblies.append(assembly)

            st.session_state.demo_current_station = 4
            counts["LINK_ASSEMBLY"] += 3
            counts["SAT_LINK_ASSEMBLY"] += 6  # Start + complete for 3

        elif step.step_number == 11:
            # Paint shop - complete station 4
            for assembly in st.session_state.demo_assemblies:
                if assembly.result == "IN_PROGRESS":
                    assembly.end_time = datetime.now()
                    assembly.result = "COMPLETED"
                    assembly.notes = "Ocean Blue - 3 coats applied, batch #PB-2025-1234"

            st.session_state.demo_current_station = 5
            counts["SAT_LINK_ASSEMBLY"] += 1

        elif step.step_number == 12:
            # Interior install - stations 5-6
            vehicle = st.session_state.demo_vehicle
            station_list = list(STATIONS.keys())

            for idx in [4, 5]:  # INTERIOR, ELECTRIC
                station_code = station_list[idx]
                assembly = Assembly(
                    vehicle_hk=vehicle.vehicle_hk,
                    station_hk=generate_hash_key(station_code),
                    start_time=datetime.now() - timedelta(minutes=15),
                    end_time=datetime.now(),
                    result="COMPLETED",
                    worker_id=f"WRK-{random.randint(100, 999)}",
                    notes="Leather seats and Tech package installed"
                )
                st.session_state.demo_assemblies.append(assembly)

            st.session_state.demo_current_station = 7
            counts["LINK_ASSEMBLY"] += 2
            counts["SAT_LINK_ASSEMBLY"] += 2

        elif step.step_number == 13:
            # Quality check - stations 7-8
            vehicle = st.session_state.demo_vehicle
            station_list = list(STATIONS.keys())

            for idx in [6, 7]:  # FINAL, QC
                station_code = station_list[idx]
                assembly = Assembly(
                    vehicle_hk=vehicle.vehicle_hk,
                    station_hk=generate_hash_key(station_code),
                    start_time=datetime.now() - timedelta(minutes=10),
                    end_time=datetime.now(),
                    result="COMPLETED",
                    worker_id=f"WRK-{random.randint(100, 999)}",
                    notes="147-point inspection PASSED" if idx == 7 else None
                )
                st.session_state.demo_assemblies.append(assembly)

            vehicle.status = "QC_PASSED"
            st.session_state.demo_current_station = 8

            counts["LINK_ASSEMBLY"] += 2
            counts["SAT_LINK_ASSEMBLY"] += 2
            counts["SAT_VEHICLE"] += 1

        elif step.step_number == 14:
            # Ready to ship
            vehicle = st.session_state.demo_vehicle
            order = st.session_state.demo_order

            vehicle.status = "READY"
            order.status = "READY_FOR_DELIVERY"

            counts["SAT_VEHICLE"] += 1
            counts["SAT_ORDER"] += 1

        elif step.step_number == 15:
            # Shipping
            vehicle = st.session_state.demo_vehicle
            customer = st.session_state.demo_customer
            order = st.session_state.demo_order

            delivery = Delivery(
                vehicle_hk=vehicle.vehicle_hk,
                customer_hk=customer.customer_hk,
                carrier="AutoVault Express",
                tracking_number=f"AVX-2025-{random.randint(10000, 99999)}",
                shipped_at=datetime.now()
            )
            st.session_state.demo_delivery = delivery

            vehicle.status = "SHIPPED"
            order.status = "SHIPPED"

            counts["LINK_DELIVERY"] += 1
            counts["SAT_LINK_DELIVERY"] += 1
            counts["SAT_ORDER"] += 1

        elif step.step_number == 16:
            # Delivery confirmed
            vehicle = st.session_state.demo_vehicle
            order = st.session_state.demo_order
            delivery = st.session_state.demo_delivery

            delivery.delivered_at = datetime.now()
            delivery.signature = st.session_state.demo_customer.first_name + " " + st.session_state.demo_customer.last_name

            vehicle.status = "DELIVERED"
            order.status = "DELIVERED"
            order.actual_delivery = datetime.now().date()

            counts["SAT_LINK_DELIVERY"] += 1
            counts["SAT_ORDER"] += 1
            counts["SAT_VEHICLE"] += 1

    def get_record_counts(self) -> Dict[str, int]:
        """Get current record counts"""
        return st.session_state.demo_record_counts

    def get_counts_by_type(self) -> Dict[str, Dict[str, int]]:
        """Get record counts grouped by type"""
        counts = st.session_state.demo_record_counts
        return {
            "Hubs": {k: v for k, v in counts.items() if k.startswith("HUB_")},
            "Links": {k: v for k, v in counts.items() if k.startswith("LINK_")},
            "Satellites": {k: v for k, v in counts.items() if k.startswith("SAT_")}
        }

    def get_total_records(self) -> int:
        """Get total record count across all tables"""
        return sum(st.session_state.demo_record_counts.values())

    def get_assembly_progress(self) -> List[Dict[str, Any]]:
        """Get assembly progress for visualization"""
        station_list = list(STATIONS.keys())
        progress = []

        for idx, (code, station) in enumerate(STATIONS.items()):
            status = "pending"
            if idx + 1 < st.session_state.demo_current_station:
                status = "completed"
            elif idx + 1 == st.session_state.demo_current_station:
                status = "in_progress"

            progress.append({
                "station_code": code,
                "station_name": station["name"],
                "sequence": station["sequence"],
                "status": status,
                "cycle_time": station["cycle_time_min"]
            })

        return progress

    def calculate_total_price(self) -> float:
        """Calculate total price from demo config"""
        config = st.session_state.demo_config
        if not config.get("model"):
            return 0

        total = config["model"]["base_price"]
        if config.get("color"):
            total += config["color"]["upcharge"]
        for opt in config.get("options", []):
            total += opt["price"]
        return total
