"""Customer simulation for AutoVault"""
from datetime import datetime
from typing import Dict, Any, Optional
from app.simulation.generator import DataGenerator
from app.data.models import Customer


class CustomerSimulator:
    """Simulates customer behavior and data"""

    def __init__(self):
        self.customers: Dict[str, Customer] = {}

    def create_customer(
        self,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
        email: Optional[str] = None,
        phone: Optional[str] = None,
        address: Optional[str] = None
    ) -> Customer:
        """Create a new customer, optionally with provided details"""
        if first_name and last_name:
            # Use provided details
            customer_id = DataGenerator.generate_customer_id()
            customer = Customer(
                customer_id=customer_id,
                first_name=first_name,
                last_name=last_name,
                email=email or DataGenerator.generate_email(first_name, last_name),
                phone=phone or DataGenerator.generate_phone(),
                address=address or DataGenerator.generate_address()
            )
        else:
            # Generate random customer
            data = DataGenerator.generate_customer()
            customer = Customer(**data)

        self.customers[customer.customer_id] = customer
        return customer

    def get_customer(self, customer_id: str) -> Optional[Customer]:
        """Get a customer by ID"""
        return self.customers.get(customer_id)

    def update_customer(self, customer_id: str, **updates) -> Optional[Customer]:
        """Update customer details (creates new satellite record in DV)"""
        customer = self.customers.get(customer_id)
        if customer:
            for key, value in updates.items():
                if hasattr(customer, key):
                    setattr(customer, key, value)
            customer.load_dts = datetime.now()
        return customer

    def get_all_customers(self):
        """Get all customers"""
        return list(self.customers.values())

    def get_customer_count(self) -> int:
        """Get total customer count"""
        return len(self.customers)

    def create_demo_customer(self) -> Customer:
        """Create the demo customer (Sarah Chen)"""
        from app.config import DEMO_CUSTOMER
        customer = Customer(**DEMO_CUSTOMER)
        self.customers[customer.customer_id] = customer
        return customer
