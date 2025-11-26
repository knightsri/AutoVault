"""Assembly simulation for AutoVault"""
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
import random
from app.simulation.generator import DataGenerator
from app.data.models import Assembly, generate_hash_key
from app.config import STATIONS


class AssemblySimulator:
    """Simulates the assembly line process"""

    def __init__(self):
        self.assemblies: Dict[str, List[Assembly]] = {}  # VIN -> assemblies
        self.station_list = list(STATIONS.keys())

    def start_assembly(self, vehicle_hk: str, vin: str) -> Assembly:
        """Start assembly at the first station"""
        station_code = self.station_list[0]
        station = STATIONS[station_code]

        assembly = Assembly(
            vehicle_hk=vehicle_hk,
            station_hk=generate_hash_key(station_code),
            start_time=datetime.now(),
            result="IN_PROGRESS",
            worker_id=DataGenerator.generate_worker_id()
        )

        if vin not in self.assemblies:
            self.assemblies[vin] = []
        self.assemblies[vin].append(assembly)

        return assembly

    def complete_station(
        self,
        vin: str,
        station_index: int,
        notes: Optional[str] = None
    ) -> Optional[Assembly]:
        """Complete assembly at a station"""
        if vin not in self.assemblies:
            return None

        # Find in-progress assembly at this station
        station_code = self.station_list[station_index]
        station_hk = generate_hash_key(station_code)

        for assembly in self.assemblies[vin]:
            if assembly.station_hk == station_hk and assembly.result == "IN_PROGRESS":
                assembly.end_time = datetime.now()
                assembly.result = "COMPLETED"
                if notes:
                    assembly.notes = notes
                return assembly

        return None

    def advance_to_next_station(self, vehicle_hk: str, vin: str, current_station: int) -> Optional[Assembly]:
        """Move to the next station"""
        if current_station >= len(self.station_list):
            return None

        # Complete current station
        self.complete_station(vin, current_station - 1)

        # Start next station
        next_index = current_station  # 0-indexed from 1-indexed
        station_code = self.station_list[next_index]
        station = STATIONS[station_code]

        assembly = Assembly(
            vehicle_hk=vehicle_hk,
            station_hk=generate_hash_key(station_code),
            start_time=datetime.now(),
            result="IN_PROGRESS",
            worker_id=DataGenerator.generate_worker_id()
        )

        self.assemblies[vin].append(assembly)
        return assembly

    def get_vehicle_assemblies(self, vin: str) -> List[Assembly]:
        """Get all assemblies for a vehicle"""
        return self.assemblies.get(vin, [])

    def get_current_station(self, vin: str) -> int:
        """Get current station number (1-indexed) for a vehicle"""
        assemblies = self.get_vehicle_assemblies(vin)
        if not assemblies:
            return 0

        # Count completed stations
        completed = sum(1 for a in assemblies if a.result == "COMPLETED")

        # Check if there's an in-progress station
        in_progress = any(a.result == "IN_PROGRESS" for a in assemblies)

        return completed + (1 if in_progress else 0)

    def is_assembly_complete(self, vin: str) -> bool:
        """Check if all assembly stations are complete"""
        assemblies = self.get_vehicle_assemblies(vin)
        if len(assemblies) < len(self.station_list):
            return False

        return all(a.result == "COMPLETED" for a in assemblies)

    def get_assembly_progress(self, vin: str) -> List[Dict[str, Any]]:
        """Get assembly progress for visualization"""
        assemblies = self.get_vehicle_assemblies(vin)
        assembly_by_station = {
            a.station_hk: a for a in assemblies
        }

        progress = []
        for idx, (code, station) in enumerate(STATIONS.items()):
            station_hk = generate_hash_key(code)
            assembly = assembly_by_station.get(station_hk)

            if assembly:
                status = assembly.result.lower()
            else:
                status = "pending"

            progress.append({
                "station_code": code,
                "station_name": station["name"],
                "sequence": station["sequence"],
                "status": status,
                "cycle_time": station["cycle_time_min"],
                "start_time": assembly.start_time if assembly else None,
                "end_time": assembly.end_time if assembly else None
            })

        return progress

    def simulate_full_assembly(self, vehicle_hk: str, vin: str) -> List[Assembly]:
        """Simulate complete assembly through all stations"""
        assemblies = []
        base_time = datetime.now() - timedelta(hours=len(self.station_list))

        for idx, (code, station) in enumerate(STATIONS.items()):
            start_time = base_time + timedelta(hours=idx)
            end_time = start_time + timedelta(minutes=station["cycle_time_min"])

            assembly = Assembly(
                vehicle_hk=vehicle_hk,
                station_hk=generate_hash_key(code),
                start_time=start_time,
                end_time=end_time,
                result="COMPLETED",
                worker_id=DataGenerator.generate_worker_id(),
                notes=f"Completed at {code} station"
            )

            assemblies.append(assembly)

        self.assemblies[vin] = assemblies
        return assemblies

    def get_total_assembly_time(self, vin: str) -> Optional[timedelta]:
        """Get total assembly time for a vehicle"""
        assemblies = self.get_vehicle_assemblies(vin)
        if not assemblies:
            return None

        start = min(a.start_time for a in assemblies if a.start_time)
        end_times = [a.end_time for a in assemblies if a.end_time]

        if not end_times:
            return None

        return max(end_times) - start
