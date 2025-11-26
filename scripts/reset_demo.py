#!/usr/bin/env python3
"""
Reset script for AutoVault demo.
Clears all transactional data while preserving reference data.
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

try:
    import snowflake.connector
    HAS_SNOWFLAKE = True
except ImportError:
    HAS_SNOWFLAKE = False


def get_connection_params() -> dict:
    """Get Snowflake connection parameters from environment"""
    return {
        "account": os.getenv("SNOWFLAKE_ACCOUNT"),
        "user": os.getenv("SNOWFLAKE_USER"),
        "password": os.getenv("SNOWFLAKE_PASSWORD"),
        "warehouse": os.getenv("SNOWFLAKE_WAREHOUSE", "AUTOVAULT_WH"),
        "database": os.getenv("SNOWFLAKE_DATABASE", "AUTOVAULT"),
        "role": os.getenv("SNOWFLAKE_ROLE", "ACCOUNTADMIN"),
    }


# Tables to clear (in order for FK constraints)
TABLES_TO_CLEAR = [
    # Satellites first
    "SAT_LINK_DELIVERY",
    "SAT_LINK_ASSEMBLY",
    "SAT_LINK_BOM",
    "SAT_ORDER",
    "SAT_VEHICLE",
    "SAT_CUSTOMER",
    # Links
    "LINK_DELIVERY",
    "LINK_ASSEMBLY",
    "LINK_BOM",
    "LINK_ORDER",
    # Hubs (transactional only)
    "HUB_ORDER",
    "HUB_VEHICLE",
    "HUB_CUSTOMER",
]

# Tables to preserve (reference data)
PRESERVE_TABLES = [
    "HUB_STATION",
    "HUB_SUPPLIER",
    "HUB_PART",
    "SAT_STATION",
    "SAT_SUPPLIER",
    "SAT_PART",
    "LINK_PART_SUPPLIER",
]


def reset_database(verbose: bool = True, confirm: bool = True):
    """Reset the database to initial state"""
    if not HAS_SNOWFLAKE:
        print("Error: snowflake-connector-python not installed")
        return False

    params = get_connection_params()

    print("=" * 60)
    print("AutoVault Demo Reset")
    print("=" * 60)
    print(f"\nDatabase: {params['database']}")
    print("\nTables to be cleared:")
    for table in TABLES_TO_CLEAR:
        print(f"  - {table}")
    print("\nTables preserved (reference data):")
    for table in PRESERVE_TABLES:
        print(f"  - {table}")

    if confirm:
        response = input("\n⚠️  This will DELETE all transactional data. Continue? [y/N] ")
        if response.lower() != "y":
            print("Cancelled.")
            return False

    try:
        print("\n🔌 Connecting to Snowflake...")
        conn = snowflake.connector.connect(
            account=params["account"],
            user=params["user"],
            password=params["password"],
            database=params["database"],
            role=params["role"],
        )
        cursor = conn.cursor()
        cursor.execute("USE SCHEMA RAW_VAULT")

        print("\n🗑️  Clearing tables...")
        for table in TABLES_TO_CLEAR:
            try:
                cursor.execute(f"DELETE FROM {table}")
                count = cursor.rowcount
                if verbose:
                    print(f"  ✓ {table}: {count} rows deleted")
            except Exception as e:
                print(f"  ✗ {table}: {e}")

        # Verify
        print("\n🔍 Verifying...")
        total_remaining = 0
        for table in TABLES_TO_CLEAR:
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            count = cursor.fetchone()[0]
            total_remaining += count
            if count > 0:
                print(f"  ⚠️  {table}: {count} rows remaining")

        cursor.close()
        conn.close()

        if total_remaining == 0:
            print("\n✅ Reset completed successfully!")
        else:
            print(f"\n⚠️  Reset completed with {total_remaining} rows remaining")

        return True

    except Exception as e:
        print(f"\n❌ Reset failed: {e}")
        return False


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(description="Reset AutoVault demo database")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    parser.add_argument("--yes", "-y", action="store_true", help="Skip confirmation")
    args = parser.parse_args()

    success = reset_database(verbose=args.verbose, confirm=not args.yes)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
