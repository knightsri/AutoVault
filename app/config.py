"""Configuration constants for AutoVault"""
from typing import Dict, List, Any

# Vehicle Models
VEHICLE_MODELS: Dict[str, Dict[str, Any]] = {
    "SEDAN_STD": {
        "name": "Standard Sedan",
        "base_price": 32000,
        "build_time_days": 5,
        "description": "Reliable everyday sedan with excellent fuel economy"
    },
    "SEDAN_LUX": {
        "name": "Luxury Sedan",
        "base_price": 48000,
        "build_time_days": 7,
        "description": "Premium sedan with advanced features and superior comfort"
    },
    "SUV_STD": {
        "name": "Standard SUV",
        "base_price": 42000,
        "build_time_days": 6,
        "description": "Versatile SUV for family adventures"
    },
    "SUV_LUX": {
        "name": "Luxury SUV",
        "base_price": 62000,
        "build_time_days": 8,
        "description": "Full-size luxury SUV with premium amenities"
    },
    "SPORT": {
        "name": "Sports Coupe",
        "base_price": 55000,
        "build_time_days": 7,
        "description": "High-performance sports car with stunning design"
    },
    "TRUCK": {
        "name": "Pickup Truck",
        "base_price": 45000,
        "build_time_days": 6,
        "description": "Rugged pickup truck built for work and adventure"
    }
}

# Colors
COLORS: Dict[str, Dict[str, Any]] = {
    "BLK": {
        "name": "Obsidian Black",
        "type": "Standard",
        "upcharge": 0,
        "hex": "#1a1a1a"
    },
    "WHT": {
        "name": "Pearl White",
        "type": "Standard",
        "upcharge": 0,
        "hex": "#f5f5f5"
    },
    "SLV": {
        "name": "Metallic Silver",
        "type": "Standard",
        "upcharge": 0,
        "hex": "#c0c0c0"
    },
    "RED": {
        "name": "Racing Red",
        "type": "Premium",
        "upcharge": 800,
        "hex": "#cc0000"
    },
    "BLU": {
        "name": "Ocean Blue",
        "type": "Premium",
        "upcharge": 800,
        "hex": "#0066cc"
    },
    "GRN": {
        "name": "Forest Green",
        "type": "Premium",
        "upcharge": 800,
        "hex": "#228b22"
    },
    "GLD": {
        "name": "Champagne Gold",
        "type": "Premium",
        "upcharge": 1200,
        "hex": "#d4af37"
    }
}

# Option Packages
OPTIONS: Dict[str, Dict[str, Any]] = {
    "PERF": {
        "name": "Performance Package",
        "price": 5500,
        "description": "Sport suspension, brakes, exhaust",
        "parts": ["sport_suspension", "performance_brakes", "sport_exhaust"]
    },
    "TECH": {
        "name": "Technology Package",
        "price": 3200,
        "description": "Nav system, premium audio, HUD",
        "parts": ["navigation_system", "premium_audio", "heads_up_display"]
    },
    "SAFE": {
        "name": "Safety Package",
        "price": 2800,
        "description": "Collision avoidance, lane assist, 360 camera",
        "parts": ["collision_avoidance", "lane_assist", "camera_360"]
    },
    "LEATH": {
        "name": "Leather Interior",
        "price": 2400,
        "description": "Leather seats, steering wheel, trim",
        "parts": ["leather_seats", "leather_steering", "leather_trim"]
    },
    "PANO": {
        "name": "Panoramic Roof",
        "price": 1800,
        "description": "Glass roof panel, sunshade",
        "parts": ["panoramic_glass", "electric_sunshade"]
    },
    "TOW": {
        "name": "Towing Package",
        "price": 1200,
        "description": "Hitch, wiring, transmission cooler",
        "parts": ["tow_hitch", "trailer_wiring", "transmission_cooler"]
    }
}

# Assembly Stations
STATIONS: Dict[str, Dict[str, Any]] = {
    "CHASSIS": {
        "name": "Frame Assembly",
        "sequence": 1,
        "cycle_time_min": 45,
        "parts_count": 12,
        "description": "Vehicle frame and structural components"
    },
    "POWER": {
        "name": "Powertrain Install",
        "sequence": 2,
        "cycle_time_min": 60,
        "parts_count": 18,
        "description": "Engine/motor and transmission installation"
    },
    "BODY": {
        "name": "Body Panel Mount",
        "sequence": 3,
        "cycle_time_min": 40,
        "parts_count": 15,
        "description": "Exterior body panels and doors"
    },
    "PAINT": {
        "name": "Paint Application",
        "sequence": 4,
        "cycle_time_min": 90,
        "parts_count": 3,
        "description": "Paint booth - primer, color, clear coat"
    },
    "INTERIOR": {
        "name": "Interior Installation",
        "sequence": 5,
        "cycle_time_min": 55,
        "parts_count": 25,
        "description": "Dashboard, seats, trim, carpet"
    },
    "ELECTRIC": {
        "name": "Electrical Systems",
        "sequence": 6,
        "cycle_time_min": 50,
        "parts_count": 20,
        "description": "Wiring harness, electronics, sensors"
    },
    "FINAL": {
        "name": "Final Assembly",
        "sequence": 7,
        "cycle_time_min": 35,
        "parts_count": 10,
        "description": "Wheels, fluids, final components"
    },
    "QC": {
        "name": "Quality Control",
        "sequence": 8,
        "cycle_time_min": 30,
        "parts_count": 0,
        "description": "147-point inspection and testing"
    }
}

# Parts catalog (simplified)
PARTS: Dict[str, Dict[str, Any]] = {
    "chassis_frame": {"name": "Chassis Frame", "category": "CHASSIS", "unit_cost": 2500, "weight_kg": 350},
    "suspension_front": {"name": "Front Suspension Assembly", "category": "CHASSIS", "unit_cost": 800, "weight_kg": 45},
    "suspension_rear": {"name": "Rear Suspension Assembly", "category": "CHASSIS", "unit_cost": 750, "weight_kg": 40},
    "engine_v6": {"name": "V6 Engine", "category": "POWER", "unit_cost": 4500, "weight_kg": 180},
    "engine_v8": {"name": "V8 Engine", "category": "POWER", "unit_cost": 6500, "weight_kg": 220},
    "transmission_auto": {"name": "Automatic Transmission", "category": "POWER", "unit_cost": 2200, "weight_kg": 85},
    "body_doors": {"name": "Door Assembly Set", "category": "BODY", "unit_cost": 1800, "weight_kg": 120},
    "body_hood": {"name": "Hood Panel", "category": "BODY", "unit_cost": 450, "weight_kg": 25},
    "body_trunk": {"name": "Trunk/Tailgate", "category": "BODY", "unit_cost": 550, "weight_kg": 30},
    "paint_primer": {"name": "Primer Coat", "category": "PAINT", "unit_cost": 150, "weight_kg": 2},
    "paint_color": {"name": "Color Coat", "category": "PAINT", "unit_cost": 300, "weight_kg": 3},
    "paint_clear": {"name": "Clear Coat", "category": "PAINT", "unit_cost": 200, "weight_kg": 2},
    "seats_standard": {"name": "Standard Seat Set", "category": "INTERIOR", "unit_cost": 1200, "weight_kg": 80},
    "dashboard": {"name": "Dashboard Assembly", "category": "INTERIOR", "unit_cost": 900, "weight_kg": 35},
    "carpet": {"name": "Floor Carpet Set", "category": "INTERIOR", "unit_cost": 350, "weight_kg": 15},
    "wiring_main": {"name": "Main Wiring Harness", "category": "ELECTRIC", "unit_cost": 650, "weight_kg": 25},
    "battery": {"name": "Vehicle Battery", "category": "ELECTRIC", "unit_cost": 250, "weight_kg": 20},
    "ecu": {"name": "Engine Control Unit", "category": "ELECTRIC", "unit_cost": 800, "weight_kg": 2},
    "wheels_standard": {"name": "Standard Wheel Set", "category": "FINAL", "unit_cost": 1600, "weight_kg": 80},
    "fluids": {"name": "Fluid Package", "category": "FINAL", "unit_cost": 150, "weight_kg": 30},
}

# Suppliers
SUPPLIERS: Dict[str, Dict[str, Any]] = {
    "SUP001": {"name": "AutoFrame Industries", "country": "USA", "rating": 4.8, "lead_time_days": 3},
    "SUP002": {"name": "PowerTech Motors", "country": "Germany", "rating": 4.9, "lead_time_days": 5},
    "SUP003": {"name": "BodyWorks Ltd", "country": "Japan", "rating": 4.7, "lead_time_days": 4},
    "SUP004": {"name": "ColorMaster Paints", "country": "USA", "rating": 4.6, "lead_time_days": 2},
    "SUP005": {"name": "Interior Solutions", "country": "Mexico", "rating": 4.5, "lead_time_days": 3},
    "SUP006": {"name": "ElectroParts Inc", "country": "South Korea", "rating": 4.8, "lead_time_days": 4},
}

# Demo customer data
DEMO_CUSTOMER = {
    "customer_id": "CUST-2025-001",
    "first_name": "Sarah",
    "last_name": "Chen",
    "email": "sarah.chen@email.com",
    "phone": "+1-555-0123",
    "address": "123 Innovation Drive, Tech City, CA 94000"
}

# Demo configuration choices
DEMO_CONFIG = {
    "model": "SUV_LUX",
    "color": "BLU",
    "options": ["TECH", "LEATH"]
}

# Application settings
APP_SETTINGS = {
    "app_name": "AutoVault",
    "tagline": "Data Vault 2.0 in Motion",
    "demo_speed_default": 1.0,
    "demo_auto_loop": False,
    "record_source": "AUTOVAULT_APP"
}

# Status values
ORDER_STATUSES = [
    "PENDING",
    "CONFIRMED",
    "IN_PRODUCTION",
    "QUALITY_CHECK",
    "READY_FOR_DELIVERY",
    "SHIPPED",
    "DELIVERED"
]

VEHICLE_STATUSES = [
    "CONFIGURED",
    "ORDERED",
    "IN_PRODUCTION",
    "AT_STATION",
    "QC_PASSED",
    "READY",
    "SHIPPED",
    "DELIVERED"
]

ASSEMBLY_RESULTS = [
    "PENDING",
    "IN_PROGRESS",
    "COMPLETED",
    "REWORK_REQUIRED"
]
