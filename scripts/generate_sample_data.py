#!/usr/bin/env python3
"""
Generate sample data for AutoVault.
Creates realistic test data for development and testing.
"""
import sys
from pathlib import Path
from datetime import datetime, timedelta
import random
import json

sys.path.insert(0, str(Path(__file__).parent.parent))

from app.simulation.generator import DataGenerator
from app.simulation.customer import CustomerSimulator
from app.simulation.vehicle import VehicleSimulator
from app.simulation.assembly import AssemblySimulator
from app.simulation.delivery import DeliverySimulator
from app.config import VEHICLE_MODELS, COLORS, OPTIONS


def generate_sample_orders(count: int = 10) -> list:
    """Generate sample orders with complete lifecycle"""
    customer_sim = CustomerSimulator()
    vehicle_sim = VehicleSimulator()
    assembly_sim = AssemblySimulator()
    delivery_sim = DeliverySimulator()

    orders = []

    print(f"\n📦 Generating {count} sample orders...")

    for i in range(count):
        # Create customer
        customer = customer_sim.create_customer()

        # Configure vehicle
        model_code = random.choice(list(VEHICLE_MODELS.keys()))
        color_code = random.choice(list(COLORS.keys()))
        num_options = random.randint(0, 3)
        option_codes = random.sample(list(OPTIONS.keys()), num_options)

        config = vehicle_sim.configure_vehicle(model_code, color_code, option_codes)

        # Create vehicle
        vehicle = vehicle_sim.create_vehicle(config)

        # Create order
        order_number = DataGenerator.generate_order_number()
        build_days = VEHICLE_MODELS[model_code]["build_time_days"]

        order = {
            "order_number": order_number,
            "customer": {
                "customer_id": customer.customer_id,
                "name": f"{customer.first_name} {customer.last_name}",
                "email": customer.email,
            },
            "vehicle": {
                "vin": vehicle.vin,
                "model": config.model_name,
                "color": config.color_name,
                "options": [OPTIONS[c]["name"] for c in option_codes],
                "total_price": config.total_price,
            },
            "status": "CONFIRMED",
            "order_date": datetime.now().isoformat(),
            "estimated_delivery": (datetime.now() + timedelta(days=build_days)).date().isoformat(),
        }

        # Simulate assembly (random completion level)
        completion_level = random.choice([0, 2, 4, 6, 8])  # Stations completed
        if completion_level > 0:
            assembly_sim.simulate_full_assembly(vehicle.vehicle_hk, vehicle.vin)
            order["status"] = "IN_PRODUCTION" if completion_level < 8 else "QUALITY_CHECK"
            order["stations_completed"] = completion_level

        # Simulate delivery for completed orders
        if completion_level == 8 and random.random() > 0.3:
            delivery = delivery_sim.simulate_delivery_timeline(
                vehicle.vehicle_hk,
                customer.customer_hk,
                f"{customer.first_name} {customer.last_name}"
            )
            order["status"] = "DELIVERED"
            order["delivery"] = {
                "carrier": delivery.carrier,
                "tracking_number": delivery.tracking_number,
                "delivered_at": delivery.delivered_at.isoformat() if delivery.delivered_at else None,
            }

        orders.append(order)
        print(f"  ✓ Order {i+1}/{count}: {order_number} - {order['status']}")

    return orders


def export_to_json(data: list, filename: str):
    """Export data to JSON file"""
    output_path = Path(__file__).parent.parent / "data" / filename
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w") as f:
        json.dump(data, f, indent=2, default=str)

    print(f"\n📄 Exported to: {output_path}")


def print_summary(orders: list):
    """Print summary of generated data"""
    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)

    status_counts = {}
    total_revenue = 0

    for order in orders:
        status = order["status"]
        status_counts[status] = status_counts.get(status, 0) + 1
        total_revenue += order["vehicle"]["total_price"]

    print(f"\nTotal Orders: {len(orders)}")
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print("\nBy Status:")
    for status, count in sorted(status_counts.items()):
        print(f"  {status}: {count}")


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(description="Generate sample data for AutoVault")
    parser.add_argument("--count", "-n", type=int, default=10, help="Number of orders to generate")
    parser.add_argument("--export", "-e", action="store_true", help="Export to JSON file")
    parser.add_argument("--output", "-o", default="sample_orders.json", help="Output filename")
    args = parser.parse_args()

    print("=" * 60)
    print("AutoVault Sample Data Generator")
    print("=" * 60)

    orders = generate_sample_orders(args.count)
    print_summary(orders)

    if args.export:
        export_to_json(orders, args.output)

    print("\n✅ Done!")


if __name__ == "__main__":
    main()
