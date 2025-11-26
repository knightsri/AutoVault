"""Pydantic data models for AutoVault"""
from datetime import datetime, date
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field
import hashlib


def generate_hash_key(*args) -> str:
    """Generate MD5 hash key from business key components"""
    combined = "|".join(str(arg) for arg in args)
    return hashlib.md5(combined.encode()).hexdigest()


class Customer(BaseModel):
    """Customer entity"""
    customer_id: str
    first_name: str
    last_name: str
    email: str
    phone: str
    address: str
    customer_hk: Optional[str] = None
    load_dts: datetime = Field(default_factory=datetime.now)
    record_source: str = "AUTOVAULT_APP"

    def __init__(self, **data):
        super().__init__(**data)
        if not self.customer_hk:
            self.customer_hk = generate_hash_key(self.customer_id)


class VehicleConfig(BaseModel):
    """Vehicle configuration"""
    model_code: str
    model_name: str
    color_code: str
    color_name: str
    options: List[str] = []
    base_price: float
    color_upcharge: float = 0
    options_price: float = 0

    @property
    def total_price(self) -> float:
        return self.base_price + self.color_upcharge + self.options_price


class Vehicle(BaseModel):
    """Vehicle entity"""
    vin: str
    model_code: str
    model_name: str
    color_code: str
    color_name: str
    options: List[str] = []
    status: str = "CONFIGURED"
    config_hash: Optional[str] = None
    vehicle_hk: Optional[str] = None
    load_dts: datetime = Field(default_factory=datetime.now)
    record_source: str = "AUTOVAULT_APP"

    def __init__(self, **data):
        super().__init__(**data)
        if not self.vehicle_hk:
            self.vehicle_hk = generate_hash_key(self.vin)
        if not self.config_hash:
            self.config_hash = generate_hash_key(
                self.model_code, self.color_code, ",".join(sorted(self.options))
            )


class Order(BaseModel):
    """Order entity"""
    order_number: str
    customer_id: str
    vin: str
    status: str = "PENDING"
    total_price: float
    order_date: datetime = Field(default_factory=datetime.now)
    estimated_delivery: Optional[date] = None
    actual_delivery: Optional[date] = None
    order_hk: Optional[str] = None
    load_dts: datetime = Field(default_factory=datetime.now)
    record_source: str = "AUTOVAULT_APP"

    def __init__(self, **data):
        super().__init__(**data)
        if not self.order_hk:
            self.order_hk = generate_hash_key(self.order_number)


class Part(BaseModel):
    """Part entity"""
    part_number: str
    name: str
    description: Optional[str] = None
    category: str
    unit_cost: float
    weight_kg: float
    part_hk: Optional[str] = None
    load_dts: datetime = Field(default_factory=datetime.now)
    record_source: str = "AUTOVAULT_APP"

    def __init__(self, **data):
        super().__init__(**data)
        if not self.part_hk:
            self.part_hk = generate_hash_key(self.part_number)


class Supplier(BaseModel):
    """Supplier entity"""
    supplier_id: str
    name: str
    country: str
    rating: float
    avg_lead_time_days: int
    supplier_hk: Optional[str] = None
    load_dts: datetime = Field(default_factory=datetime.now)
    record_source: str = "AUTOVAULT_APP"

    def __init__(self, **data):
        super().__init__(**data)
        if not self.supplier_hk:
            self.supplier_hk = generate_hash_key(self.supplier_id)


class Station(BaseModel):
    """Assembly station entity"""
    station_code: str
    name: str
    description: str
    sequence_order: int
    cycle_time_min: int
    station_hk: Optional[str] = None
    load_dts: datetime = Field(default_factory=datetime.now)
    record_source: str = "AUTOVAULT_APP"

    def __init__(self, **data):
        super().__init__(**data)
        if not self.station_hk:
            self.station_hk = generate_hash_key(self.station_code)


class Assembly(BaseModel):
    """Assembly event (Link)"""
    vehicle_hk: str
    station_hk: str
    part_hk: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    result: str = "PENDING"
    worker_id: Optional[str] = None
    notes: Optional[str] = None
    assembly_lk: Optional[str] = None
    load_dts: datetime = Field(default_factory=datetime.now)
    record_source: str = "AUTOVAULT_APP"

    def __init__(self, **data):
        super().__init__(**data)
        if not self.assembly_lk:
            self.assembly_lk = generate_hash_key(
                self.vehicle_hk, self.station_hk, self.load_dts.isoformat()
            )


class Delivery(BaseModel):
    """Delivery event (Link)"""
    vehicle_hk: str
    customer_hk: str
    carrier: Optional[str] = None
    tracking_number: Optional[str] = None
    shipped_at: Optional[datetime] = None
    delivered_at: Optional[datetime] = None
    signature: Optional[str] = None
    delivery_lk: Optional[str] = None
    load_dts: datetime = Field(default_factory=datetime.now)
    record_source: str = "AUTOVAULT_APP"

    def __init__(self, **data):
        super().__init__(**data)
        if not self.delivery_lk:
            self.delivery_lk = generate_hash_key(
                self.vehicle_hk, self.customer_hk, self.load_dts.isoformat()
            )


class BillOfMaterials(BaseModel):
    """Bill of Materials (Link)"""
    vehicle_hk: str
    part_hk: str
    quantity: int = 1
    bom_lk: Optional[str] = None
    load_dts: datetime = Field(default_factory=datetime.now)
    record_source: str = "AUTOVAULT_APP"

    def __init__(self, **data):
        super().__init__(**data)
        if not self.bom_lk:
            self.bom_lk = generate_hash_key(self.vehicle_hk, self.part_hk)


class DataVaultRecordCount(BaseModel):
    """Record count for a Data Vault table"""
    table_name: str
    table_type: str  # Hub, Link, Satellite
    record_count: int


class DemoState(BaseModel):
    """Demo mode state"""
    current_step: int = 1
    is_playing: bool = False
    speed: float = 1.0
    loop_enabled: bool = False
    customer: Optional[Customer] = None
    vehicle: Optional[Vehicle] = None
    order: Optional[Order] = None
    current_station: int = 0
    assemblies: List[Assembly] = []
    delivery: Optional[Delivery] = None
    record_counts: Dict[str, int] = {}

    class Config:
        arbitrary_types_allowed = True
