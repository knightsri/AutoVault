# API Reference

## Data Models

### Customer

```python
from app.data.models import Customer

customer = Customer(
    customer_id="CUST-2025-001",
    first_name="Sarah",
    last_name="Chen",
    email="sarah.chen@email.com",
    phone="+1-555-0123",
    address="123 Main St, City, ST 12345"
)
```

**Fields**:
- `customer_id`: Unique customer identifier
- `first_name`, `last_name`: Customer name
- `email`: Email address
- `phone`: Phone number
- `address`: Street address
- `customer_hk`: Auto-generated MD5 hash key
- `load_dts`: Load timestamp
- `record_source`: Source system

### Vehicle

```python
from app.data.models import Vehicle

vehicle = Vehicle(
    vin="1AV2B3C4D5E6F7G8H",
    model_code="SUV_LUX",
    model_name="Luxury SUV",
    color_code="BLU",
    color_name="Ocean Blue",
    options=["TECH", "LEATH"],
    status="ORDERED"
)
```

**Fields**:
- `vin`: Vehicle Identification Number (17 chars)
- `model_code`, `model_name`: Vehicle model
- `color_code`, `color_name`: Color selection
- `options`: List of option package codes
- `status`: Current status
- `vehicle_hk`: Auto-generated hash key
- `config_hash`: Hash of configuration

### Order

```python
from app.data.models import Order

order = Order(
    order_number="ORD-2025-12345",
    customer_id="CUST-2025-001",
    vin="1AV2B3C4D5E6F7G8H",
    status="CONFIRMED",
    total_price=67400.00,
    estimated_delivery=date(2025, 1, 15)
)
```

**Fields**:
- `order_number`: Unique order reference
- `customer_id`: Customer reference
- `vin`: Vehicle reference
- `status`: Order status
- `total_price`: Total price
- `order_date`: Order date
- `estimated_delivery`: Expected delivery date
- `actual_delivery`: Actual delivery date

### Assembly

```python
from app.data.models import Assembly

assembly = Assembly(
    vehicle_hk="abc123...",
    station_hk="def456...",
    start_time=datetime.now(),
    result="IN_PROGRESS",
    worker_id="WRK-123"
)
```

**Fields**:
- `vehicle_hk`: Vehicle hash key
- `station_hk`: Station hash key
- `part_hk`: Optional part hash key
- `start_time`, `end_time`: Assembly timing
- `result`: PENDING, IN_PROGRESS, COMPLETED
- `worker_id`: Worker identifier
- `notes`: Additional notes

### Delivery

```python
from app.data.models import Delivery

delivery = Delivery(
    vehicle_hk="abc123...",
    customer_hk="xyz789...",
    carrier="AutoVault Express",
    tracking_number="AVX-2025-12345"
)
```

## Demo Engine

### DemoEngine Class

```python
from app.demo.engine import DemoEngine

engine = DemoEngine()

# Navigation
engine.next_step()
engine.prev_step()
engine.go_to_step(5)
engine.reset()

# Playback
engine.play()
engine.pause()
engine.toggle_play()
engine.set_speed(1.5)

# State
step = engine.get_current_step()
counts = engine.get_record_counts()
progress = engine.get_assembly_progress()
```

### Demo Steps

```python
from app.demo.steps import DEMO_STEPS, get_step, get_total_steps

# Get all steps
for step in DEMO_STEPS:
    print(f"Step {step.step_number}: {step.scene}")

# Get specific step
step = get_step(7)  # Place Order step

# Step properties
step.step_number   # 1-16
step.scene         # "Place Order"
step.duration_sec  # 6
step.narration     # Story text
step.dv_insight    # Data Vault insight
step.visualization # Visualization type
step.data_changes  # Tables updated
```

## Simulation

### DataGenerator

```python
from app.simulation.generator import DataGenerator

# Generate customer data
customer = DataGenerator.generate_customer()
customer_id = DataGenerator.generate_customer_id()
first, last = DataGenerator.generate_name()
email = DataGenerator.generate_email(first, last)

# Generate vehicle data
vin = DataGenerator.generate_vin()
order_number = DataGenerator.generate_order_number()

# Generate hash keys
hash_key = DataGenerator.generate_hash_key("business", "key")
```

### CustomerSimulator

```python
from app.simulation.customer import CustomerSimulator

sim = CustomerSimulator()

# Create customer
customer = sim.create_customer(
    first_name="John",
    last_name="Doe",
    email="john@example.com"
)

# Get customer
customer = sim.get_customer("CUST-2025-001")

# Update customer
customer = sim.update_customer("CUST-2025-001", email="new@example.com")
```

### VehicleSimulator

```python
from app.simulation.vehicle import VehicleSimulator

sim = VehicleSimulator()

# Configure
config = sim.configure_vehicle(
    model_code="SUV_LUX",
    color_code="BLU",
    options=["TECH", "LEATH"]
)
print(config.total_price)  # 67400

# Create vehicle
vehicle = sim.create_vehicle(config)

# Update status
sim.update_status(vehicle.vin, "IN_PRODUCTION")
```

### AssemblySimulator

```python
from app.simulation.assembly import AssemblySimulator

sim = AssemblySimulator()

# Start assembly
assembly = sim.start_assembly(vehicle_hk, vin)

# Complete station
sim.complete_station(vin, 0, notes="Completed successfully")

# Advance to next station
sim.advance_to_next_station(vehicle_hk, vin, 1)

# Get progress
progress = sim.get_assembly_progress(vin)
current = sim.get_current_station(vin)
is_complete = sim.is_assembly_complete(vin)
```

### DeliverySimulator

```python
from app.simulation.delivery import DeliverySimulator

sim = DeliverySimulator()

# Create delivery
delivery = sim.create_delivery(vehicle_hk, customer_hk)

# Ship
sim.ship_delivery(delivery.delivery_lk)

# Confirm delivery
sim.confirm_delivery(delivery.delivery_lk, signature="John Doe")
```

## Configuration

### Vehicle Models

```python
from app.config import VEHICLE_MODELS

for code, model in VEHICLE_MODELS.items():
    print(f"{model['name']}: ${model['base_price']}")
```

| Code | Name | Base Price | Build Days |
|------|------|------------|------------|
| SEDAN_STD | Standard Sedan | $32,000 | 5 |
| SEDAN_LUX | Luxury Sedan | $48,000 | 7 |
| SUV_STD | Standard SUV | $42,000 | 6 |
| SUV_LUX | Luxury SUV | $62,000 | 8 |
| SPORT | Sports Coupe | $55,000 | 7 |
| TRUCK | Pickup Truck | $45,000 | 6 |

### Colors

```python
from app.config import COLORS

for code, color in COLORS.items():
    print(f"{color['name']}: +${color['upcharge']}")
```

### Options

```python
from app.config import OPTIONS

for code, opt in OPTIONS.items():
    print(f"{opt['name']}: +${opt['price']}")
```

### Stations

```python
from app.config import STATIONS

for code, station in STATIONS.items():
    print(f"{station['sequence']}. {station['name']}: {station['cycle_time_min']} min")
```

## UI Components

### Header

```python
from app.ui.components.header import render_header

mode = render_header(current_mode="demo")  # Returns new mode if changed
```

### Narrator

```python
from app.ui.components.narrator import render_narrator

render_narrator(demo_step)
```

### Playback Controls

```python
from app.ui.components.playback import render_playback_controls

render_playback_controls(
    current_step=5,
    is_playing=True,
    speed=1.0,
    on_prev=lambda: None,
    on_play_pause=lambda: None,
    on_next=lambda: None,
    on_speed_change=lambda s: None,
    on_step_jump=lambda n: None
)
```

### Assembly View

```python
from app.ui.components.assembly_view import render_assembly_view

render_assembly_view(current_station=4)
```

### Data Vault Visualization

```python
from app.ui.components.data_vault_viz import render_data_vault_viz

render_data_vault_viz(
    record_counts={"HUB_CUSTOMER": 1, ...},
    highlighted_tables=["SAT_VEHICLE"]
)
```

### Metrics

```python
from app.ui.components.metrics import render_metrics

render_metrics(record_counts, show_all=True)
```
