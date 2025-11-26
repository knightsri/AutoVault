"""Data generation utilities for AutoVault"""
import random
import string
import hashlib
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional


class DataGenerator:
    """Generates realistic data for AutoVault simulation"""

    # First names pool
    FIRST_NAMES = [
        "James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda",
        "William", "Elizabeth", "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica",
        "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Nancy", "Daniel", "Lisa",
        "Matthew", "Betty", "Anthony", "Margaret", "Mark", "Sandra", "Donald", "Ashley",
        "Steven", "Kimberly", "Paul", "Emily", "Andrew", "Donna", "Joshua", "Michelle",
        "Kenneth", "Dorothy", "Kevin", "Carol", "Brian", "Amanda", "George", "Melissa"
    ]

    # Last names pool
    LAST_NAMES = [
        "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
        "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson",
        "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson",
        "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson", "Walker",
        "Young", "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores",
        "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell", "Chen"
    ]

    # Street names pool
    STREET_NAMES = [
        "Main", "Oak", "Maple", "Cedar", "Pine", "Elm", "Washington", "Lake",
        "Hill", "Park", "Forest", "River", "Spring", "Valley", "Sunset", "Highland",
        "Meadow", "Garden", "Church", "School", "Market", "Center", "North", "South"
    ]

    STREET_TYPES = ["Street", "Avenue", "Drive", "Lane", "Road", "Boulevard", "Way", "Circle"]

    CITIES = [
        ("New York", "NY"), ("Los Angeles", "CA"), ("Chicago", "IL"), ("Houston", "TX"),
        ("Phoenix", "AZ"), ("Philadelphia", "PA"), ("San Antonio", "TX"), ("San Diego", "CA"),
        ("Dallas", "TX"), ("San Jose", "CA"), ("Austin", "TX"), ("Jacksonville", "FL"),
        ("Fort Worth", "TX"), ("Columbus", "OH"), ("Charlotte", "NC"), ("Seattle", "WA"),
        ("Denver", "CO"), ("Boston", "MA"), ("Portland", "OR"), ("Las Vegas", "NV")
    ]

    @classmethod
    def generate_customer_id(cls) -> str:
        """Generate a unique customer ID"""
        date_part = datetime.now().strftime("%Y%m%d")
        random_part = random.randint(1000, 9999)
        return f"CUST-{date_part}-{random_part}"

    @classmethod
    def generate_name(cls) -> tuple:
        """Generate a random first and last name"""
        first = random.choice(cls.FIRST_NAMES)
        last = random.choice(cls.LAST_NAMES)
        return first, last

    @classmethod
    def generate_email(cls, first_name: str, last_name: str) -> str:
        """Generate an email address"""
        domains = ["gmail.com", "yahoo.com", "outlook.com", "email.com", "mail.com"]
        separators = [".", "_", ""]
        sep = random.choice(separators)
        domain = random.choice(domains)
        num = random.randint(1, 99) if random.random() > 0.5 else ""
        return f"{first_name.lower()}{sep}{last_name.lower()}{num}@{domain}"

    @classmethod
    def generate_phone(cls) -> str:
        """Generate a phone number"""
        area = random.randint(200, 999)
        prefix = random.randint(200, 999)
        line = random.randint(1000, 9999)
        return f"+1-{area}-{prefix}-{line}"

    @classmethod
    def generate_address(cls) -> str:
        """Generate a street address"""
        number = random.randint(1, 9999)
        street = random.choice(cls.STREET_NAMES)
        street_type = random.choice(cls.STREET_TYPES)
        city, state = random.choice(cls.CITIES)
        zip_code = random.randint(10000, 99999)
        return f"{number} {street} {street_type}, {city}, {state} {zip_code}"

    @classmethod
    def generate_vin(cls) -> str:
        """Generate a Vehicle Identification Number"""
        # VIN format: 17 characters, excluding I, O, Q
        chars = string.ascii_uppercase + string.digits
        chars = chars.replace('I', '').replace('O', '').replace('Q', '')
        # Start with world manufacturer identifier
        wmi = "1AV"  # AutoVault manufacturer code
        return wmi + ''.join(random.choices(chars, k=14))

    @classmethod
    def generate_order_number(cls) -> str:
        """Generate an order number"""
        date_part = datetime.now().strftime("%Y%m%d")
        random_part = random.randint(10000, 99999)
        return f"ORD-{date_part}-{random_part}"

    @classmethod
    def generate_tracking_number(cls) -> str:
        """Generate a shipping tracking number"""
        carrier_prefix = random.choice(["AVX", "UPS", "FDX", "DHL"])
        year = datetime.now().year
        random_part = random.randint(10000, 99999)
        return f"{carrier_prefix}-{year}-{random_part}"

    @classmethod
    def generate_worker_id(cls) -> str:
        """Generate a worker ID"""
        return f"WRK-{random.randint(100, 999)}"

    @classmethod
    def generate_hash_key(cls, *args) -> str:
        """Generate MD5 hash key from components"""
        combined = "|".join(str(arg) for arg in args)
        return hashlib.md5(combined.encode()).hexdigest()

    @classmethod
    def generate_customer(cls) -> Dict[str, Any]:
        """Generate a complete customer record"""
        first_name, last_name = cls.generate_name()
        customer_id = cls.generate_customer_id()

        return {
            "customer_id": customer_id,
            "first_name": first_name,
            "last_name": last_name,
            "email": cls.generate_email(first_name, last_name),
            "phone": cls.generate_phone(),
            "address": cls.generate_address(),
            "customer_hk": cls.generate_hash_key(customer_id),
            "load_dts": datetime.now(),
            "record_source": "AUTOVAULT_APP"
        }

    @classmethod
    def generate_random_config(cls) -> Dict[str, Any]:
        """Generate a random vehicle configuration"""
        from app.config import VEHICLE_MODELS, COLORS, OPTIONS

        model_code = random.choice(list(VEHICLE_MODELS.keys()))
        color_code = random.choice(list(COLORS.keys()))

        # Random options (0-3 options)
        num_options = random.randint(0, 3)
        option_codes = random.sample(list(OPTIONS.keys()), min(num_options, len(OPTIONS)))

        return {
            "model": model_code,
            "color": color_code,
            "options": option_codes
        }

    @classmethod
    def calculate_price(cls, model_code: str, color_code: str, option_codes: List[str]) -> float:
        """Calculate total price for a configuration"""
        from app.config import VEHICLE_MODELS, COLORS, OPTIONS

        base = VEHICLE_MODELS[model_code]["base_price"]
        color_upcharge = COLORS[color_code]["upcharge"]
        options_price = sum(OPTIONS[code]["price"] for code in option_codes)

        return base + color_upcharge + options_price

    @classmethod
    def generate_batch_customers(cls, count: int) -> List[Dict[str, Any]]:
        """Generate a batch of customers"""
        return [cls.generate_customer() for _ in range(count)]
