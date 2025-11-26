#!/usr/bin/env python3
"""
Setup script for AutoVault Snowflake database.
Runs all DDL scripts to create the Data Vault schema.
"""
import os
import sys
from pathlib import Path
from typing import Optional

# Add parent directory to path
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


def validate_params(params: dict) -> bool:
    """Validate required connection parameters"""
    required = ["account", "user", "password"]
    missing = [p for p in required if not params.get(p)]

    if missing:
        print(f"Error: Missing required environment variables:")
        for p in missing:
            print(f"  - SNOWFLAKE_{p.upper()}")
        return False
    return True


def run_sql_file(cursor, filepath: Path, verbose: bool = True):
    """Execute a SQL file"""
    if verbose:
        print(f"\n📄 Running: {filepath.name}")

    with open(filepath, "r") as f:
        sql_content = f.read()

    # Split by semicolons but handle comments
    statements = []
    current = []

    for line in sql_content.split("\n"):
        stripped = line.strip()

        # Skip empty lines and comments at statement level
        if not stripped or stripped.startswith("--"):
            continue

        current.append(line)

        if stripped.endswith(";"):
            statement = "\n".join(current)
            statements.append(statement)
            current = []

    # Execute each statement
    for idx, statement in enumerate(statements):
        try:
            cursor.execute(statement)
            if verbose:
                print(f"  ✓ Statement {idx + 1}/{len(statements)} executed")
        except Exception as e:
            print(f"  ✗ Statement {idx + 1} failed: {e}")
            # Continue with other statements


def run_setup(verbose: bool = True, dry_run: bool = False):
    """Run the complete Snowflake setup"""
    if not HAS_SNOWFLAKE:
        print("Error: snowflake-connector-python not installed")
        print("Install with: pip install snowflake-connector-python")
        return False

    params = get_connection_params()
    if not validate_params(params):
        return False

    # Get SQL files
    sql_dir = Path(__file__).parent.parent / "snowflake" / "setup"
    sql_files = sorted(sql_dir.glob("*.sql"))

    if not sql_files:
        print(f"Error: No SQL files found in {sql_dir}")
        return False

    print("=" * 60)
    print("AutoVault Snowflake Setup")
    print("=" * 60)
    print(f"\nAccount: {params['account']}")
    print(f"User: {params['user']}")
    print(f"Database: {params['database']}")
    print(f"\nSQL files to execute:")
    for f in sql_files:
        print(f"  - {f.name}")

    if dry_run:
        print("\n[DRY RUN] Would execute the above files")
        return True

    print("\n" + "-" * 60)

    try:
        # Connect to Snowflake
        print("\n🔌 Connecting to Snowflake...")
        conn = snowflake.connector.connect(
            account=params["account"],
            user=params["user"],
            password=params["password"],
            role=params["role"],
        )
        cursor = conn.cursor()
        print("  ✓ Connected successfully")

        # Run each SQL file
        for sql_file in sql_files:
            run_sql_file(cursor, sql_file, verbose)

        # Verify setup
        print("\n" + "-" * 60)
        print("\n🔍 Verifying setup...")

        cursor.execute("USE DATABASE AUTOVAULT")
        cursor.execute("USE SCHEMA RAW_VAULT")

        # Count tables
        cursor.execute("""
            SELECT table_type, COUNT(*)
            FROM information_schema.tables
            WHERE table_schema = 'RAW_VAULT'
            GROUP BY table_type
        """)
        for row in cursor.fetchall():
            print(f"  {row[0]}: {row[1]} objects")

        cursor.close()
        conn.close()

        print("\n" + "=" * 60)
        print("✅ Setup completed successfully!")
        print("=" * 60)
        return True

    except Exception as e:
        print(f"\n❌ Setup failed: {e}")
        return False


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(description="Setup AutoVault Snowflake database")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be executed")
    args = parser.parse_args()

    success = run_setup(verbose=args.verbose, dry_run=args.dry_run)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
