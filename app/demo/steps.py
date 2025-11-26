"""Demo step definitions for AutoVault"""
from typing import Dict, Any, List
from dataclasses import dataclass


@dataclass
class DemoStep:
    """A single demo step"""
    step_number: int
    scene: str
    duration_sec: int
    narration: str
    dv_insight: str
    visualization: str  # Type of visualization to show
    data_changes: List[str]  # Tables that get updated


DEMO_STEPS: List[DemoStep] = [
    DemoStep(
        step_number=1,
        scene="Intro",
        duration_sec=8,
        narration="Welcome to AutoVault - watch Data Vault 2.0 in action as we build a car from order to delivery.",
        dv_insight="Data Vault separates business keys (Hubs), relationships (Links), and descriptive data (Satellites) for maximum flexibility.",
        visualization="intro",
        data_changes=[]
    ),
    DemoStep(
        step_number=2,
        scene="Customer Arrives",
        duration_sec=6,
        narration="Meet Sarah Chen. She's ready to configure her dream car.",
        dv_insight="HUB_CUSTOMER stores her unique ID. SAT_CUSTOMER captures her details - and will track any changes over time.",
        visualization="customer",
        data_changes=["HUB_CUSTOMER", "SAT_CUSTOMER"]
    ),
    DemoStep(
        step_number=3,
        scene="Select Model",
        duration_sec=6,
        narration="Sarah chooses a Luxury SUV - perfect for her family adventures.",
        dv_insight="The model selection is just data - it won't create records until she places the order.",
        visualization="model_select",
        data_changes=[]
    ),
    DemoStep(
        step_number=4,
        scene="Choose Color",
        duration_sec=5,
        narration="Ocean Blue catches her eye - a premium color with excellent resale value.",
        dv_insight="Configuration choices will be stored as JSON in SAT_VEHICLE.options - flexible schema within structured vault.",
        visualization="color_select",
        data_changes=[]
    ),
    DemoStep(
        step_number=5,
        scene="Add Options",
        duration_sec=6,
        narration="Technology Package and Leather Interior complete her perfect build.",
        dv_insight="Each option affects the Bill of Materials - more parts, more assembly steps, more satellite records.",
        visualization="options_select",
        data_changes=[]
    ),
    DemoStep(
        step_number=6,
        scene="Review Config",
        duration_sec=5,
        narration="Total price: $67,400. Estimated build time: 8 days.",
        dv_insight="Pricing logic lives in the Information Mart - Raw Vault stores facts, marts calculate insights.",
        visualization="review",
        data_changes=[]
    ),
    DemoStep(
        step_number=7,
        scene="Place Order",
        duration_sec=6,
        narration="Order confirmed! VIN 1AV2B3C4D5E6F7G8H assigned.",
        dv_insight="Three Hubs populated: HUB_ORDER, HUB_VEHICLE, HUB_CUSTOMER. LINK_ORDER connects them. Satellites capture initial state.",
        visualization="order_placed",
        data_changes=["HUB_VEHICLE", "HUB_ORDER", "SAT_VEHICLE", "SAT_ORDER", "LINK_ORDER"]
    ),
    DemoStep(
        step_number=8,
        scene="BOM Explosion",
        duration_sec=7,
        narration="The system identifies 87 parts needed across 8 assembly stations.",
        dv_insight="LINK_BOM connects HUB_VEHICLE to each HUB_PART. This is Data Vault handling many-to-many relationships elegantly.",
        visualization="bom",
        data_changes=["LINK_BOM", "SAT_LINK_BOM"]
    ),
    DemoStep(
        step_number=9,
        scene="Build Starts",
        duration_sec=5,
        narration="Production begins! The chassis enters Station 1.",
        dv_insight="LINK_ASSEMBLY created with vehicle + station + timestamp. SAT_LINK_ASSEMBLY will track duration and results.",
        visualization="assembly_start",
        data_changes=["LINK_ASSEMBLY", "SAT_LINK_ASSEMBLY", "SAT_VEHICLE"]
    ),
    DemoStep(
        step_number=10,
        scene="Assembly Progress",
        duration_sec=10,
        narration="Watch the vehicle move through each station - chassis, powertrain, body, paint...",
        dv_insight="Each station completion creates a new LINK_ASSEMBLY record. Time-variant history preserved automatically.",
        visualization="assembly_progress",
        data_changes=["LINK_ASSEMBLY", "SAT_LINK_ASSEMBLY"]
    ),
    DemoStep(
        step_number=11,
        scene="Paint Shop",
        duration_sec=6,
        narration="Ocean Blue applied in the paint booth - 3 coats for that perfect finish.",
        dv_insight="SAT_LINK_ASSEMBLY captures paint batch number, booth temp, cure time - full traceability.",
        visualization="paint",
        data_changes=["LINK_ASSEMBLY", "SAT_LINK_ASSEMBLY"]
    ),
    DemoStep(
        step_number=12,
        scene="Interior Install",
        duration_sec=6,
        narration="Leather seats, tech dashboard, premium audio - Sarah's options come to life.",
        dv_insight="Option packages trigger specific LINK_BOM entries - the vault tracks exactly which parts went into her vehicle.",
        visualization="interior",
        data_changes=["LINK_ASSEMBLY", "SAT_LINK_ASSEMBLY"]
    ),
    DemoStep(
        step_number=13,
        scene="Quality Check",
        duration_sec=6,
        narration="Final inspection: 147-point checklist completed. Result: PASSED.",
        dv_insight="SAT_LINK_ASSEMBLY for QC station stores all inspection results - audit trail forever preserved.",
        visualization="qc",
        data_changes=["LINK_ASSEMBLY", "SAT_LINK_ASSEMBLY", "SAT_VEHICLE"]
    ),
    DemoStep(
        step_number=14,
        scene="Ready to Ship",
        duration_sec=5,
        narration="Vehicle complete! Status updated to READY_FOR_DELIVERY.",
        dv_insight="SAT_VEHICLE gets a new record with updated status. Old record preserved - we can query any point in time.",
        visualization="ready",
        data_changes=["SAT_VEHICLE", "SAT_ORDER"]
    ),
    DemoStep(
        step_number=15,
        scene="Delivery",
        duration_sec=7,
        narration="Shipped via AutoVault Express. Tracking: AVX-2025-88421.",
        dv_insight="LINK_DELIVERY created. SAT_LINK_DELIVERY captures carrier, tracking, ship date.",
        visualization="shipping",
        data_changes=["LINK_DELIVERY", "SAT_LINK_DELIVERY", "SAT_ORDER"]
    ),
    DemoStep(
        step_number=16,
        scene="Confirmed",
        duration_sec=8,
        narration="Sarah signs for her new SUV. Order complete!",
        dv_insight="SAT_LINK_DELIVERY updated with delivery timestamp and signature. The complete history lives in the vault forever.",
        visualization="delivered",
        data_changes=["SAT_LINK_DELIVERY", "SAT_ORDER", "SAT_VEHICLE"]
    ),
]


def get_step(step_number: int) -> DemoStep:
    """Get a demo step by number (1-indexed)"""
    if 1 <= step_number <= len(DEMO_STEPS):
        return DEMO_STEPS[step_number - 1]
    return DEMO_STEPS[0]


def get_total_steps() -> int:
    """Get total number of demo steps"""
    return len(DEMO_STEPS)


def get_step_progress(step_number: int) -> float:
    """Get progress percentage for a step (0-100)"""
    return (step_number / len(DEMO_STEPS)) * 100
