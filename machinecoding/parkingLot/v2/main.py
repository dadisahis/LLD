from enum import Enum
import uuid
from datetime import datetime, timedelta
import math

class VehicleType(Enum):
    TWO_WHEELER= "1"
    CAR= "2"
    TRUCK= "3"
class SpotType(Enum):
    TWO_WHEELER= "1"
    COMPACT="2"
    LARGE= "3"

class Vehicle:
    def __init__(self, id, type: VehicleType):
        self.id=id
        self.type = type

class TicketStatus(Enum):
    ISSUED= "1"
    CLOSED="2"
    CANCELLED="3"

class ParkingSpot:
    price_mp = {
        SpotType.TWO_WHEELER: 20,
        SpotType.COMPACT: 40,
        SpotType.LARGE: 60
    }
    def __init__(self, id, type: SpotType):
        self.id = id
        self.type = type
        self.occupied_by = None
        self.price_per_hour = self.price_mp[type]
    def is_available(self):
        return self.occupied_by is None
    def can_accomodate(self, vehicle:Vehicle):
        spot_mp = {
            SpotType.TWO_WHEELER : [VehicleType.TWO_WHEELER],
            SpotType.COMPACT : [VehicleType.CAR, VehicleType.TWO_WHEELER],
            SpotType.LARGE: [VehicleType.TRUCK, VehicleType.CAR, VehicleType.TWO_WHEELER]
        }
        return vehicle.type in spot_mp[self.type]
    def allocate(self,vehicle: Vehicle):
        if self.is_available() and self.can_accomodate(vehicle):
            self.occupied_by = vehicle
            return True
        return False 
    def release(self):
        if self.occupied_by:
            self.occupied_by = None
            return True
        return False
class ParkingFloor:
    def __init__(self, id, spots: list[ParkingSpot]):
        self.id = id
        self.spots = spots
    def get_available_spots(self):
        return [spt for spt in self.spots if spt.is_available()]
    def are_available_spots(self):
        return any(spt.is_available() for spt in self.spots)
    def find_available_spot(self, vehicle):
        spot = None
        for spt in self.spots:
            if spt.is_available() and spt.can_accomodate(vehicle):
                spot=spt
                break
        return spot
class ParkingLot:
    def __init__(self, id, floors: list[ParkingFloor]):
        self.id = id
        self.floors = floors

    def find_available_spot(self, vehicle):
        spot = None
        for floor in self.floors:
            spot = floor.find_available_spot(vehicle)
            if spot:
                return spot
class Ticket:
    def __init__(self, id: str, vehicle:Vehicle, parking_spot:ParkingSpot, status:TicketStatus, entry_time, exit_time=None):
        self.id = id
        self.vehicle = vehicle
        self.parking_spot=parking_spot
        self.entry_time =entry_time
        self.exit_time =exit_time
        self.status = status
    def close(self):
        if self.status != TicketStatus.ISSUED:
            raise ValueError("Ticket is not active")
        self.exit_time = datetime.now()
        self.status = TicketStatus.CLOSED

class FeeCalculator:
    @staticmethod
    def calculate_fee(ticket: Ticket):
        if ticket.status in [TicketStatus.ISSUED, TicketStatus.CANCELLED] or ticket.entry_time > ticket.exit_time:
            raise Exception("Invalid Operation")
        pph = ticket.parking_spot.price_per_hour
        return math.ceil(((ticket.exit_time - ticket.entry_time).total_seconds() / 3600)) * pph

class ParkingAllocationService:
    def __init__(self, fee_calc, parkingLot: ParkingLot):
        self.lot = parkingLot
        self.tickets = {}
        self.fee_calc = fee_calc
    def park_vehicle(self, vehicle: Vehicle):
        spot = self.lot.find_available_spot(vehicle)
        if not spot:
            print(f"No spot available for vehicle type:{vehicle.type}")
            return 
        if spot.allocate(vehicle):
            ticket_id = uuid.uuid4()
            ticket_obj = Ticket(ticket_id, vehicle, spot, status=TicketStatus.ISSUED, entry_time=datetime.now())
            self.tickets[ticket_id]= ticket_obj
            print("Vehice Parket successfully")
            return ticket_obj
        else:
            print("Vehicle Couldnt Park")
            return None

    def unpark_vehicle(self, ticket_id):
        if ticket_id in self.tickets:
            
            ticket_obj = self.tickets[ticket_id]
            if ticket_obj.status in [TicketStatus.CLOSED, TicketStatus.CANCELLED]:
                print("Ticket invalid")
                return
            ticket_obj.close()
            
            amount = self.fee_calc.calculate_fee(ticket_obj)
            print(f"Vehicle has to pay:{amount}")
            ticket_obj.parking_spot.release()
            return amount, ticket_obj
            

        else:
            print("No ticket found")
            return

def create_parking_lot():
    # Floor 1
    floor1_spots = [
        ParkingSpot("F1-S1", SpotType.TWO_WHEELER),
        ParkingSpot("F1-S2", SpotType.TWO_WHEELER),
        ParkingSpot("F1-S3", SpotType.COMPACT),
        ParkingSpot("F1-S4", SpotType.COMPACT),
        ParkingSpot("F1-S5", SpotType.LARGE),
    ]

    # Floor 2
    floor2_spots = [
        ParkingSpot("F2-S1", SpotType.TWO_WHEELER),
        ParkingSpot("F2-S2", SpotType.COMPACT),
        ParkingSpot("F2-S3", SpotType.LARGE),
        ParkingSpot("F2-S4", SpotType.LARGE),
    ]

    floor1 = ParkingFloor("F1", floor1_spots)
    floor2 = ParkingFloor("F2", floor2_spots)

    return ParkingLot("P1", [floor1, floor2])

lot = create_parking_lot()
fee_calculator = FeeCalculator()
service = ParkingAllocationService(fee_calculator, lot)

# 1. Car gets a compatible Compact spot
car = Vehicle("V1", VehicleType.CAR)
ticket = service.park_vehicle(car)

assert ticket is not None
assert ticket.parking_spot.type in [SpotType.COMPACT, SpotType.LARGE]
assert not ticket.parking_spot.is_available()


# 2. Truck cannot occupy a Compact spot
compact_spot = ParkingSpot("S10", SpotType.COMPACT)
truck = Vehicle("V2", VehicleType.TRUCK)

assert compact_spot.allocate(truck) is False
assert compact_spot.is_available()


# 3. No compatible spot when the lot is full
truck_tickets = []

for i in range(3):
    truck = Vehicle(f"TRUCK-{i}", VehicleType.TRUCK)
    truck_ticket = service.park_vehicle(truck)

    assert truck_ticket is not None
    assert truck_ticket.parking_spot.type == SpotType.LARGE

    truck_tickets.append(truck_ticket)

# Now no compatible spot should be available for another truck
another_truck = Vehicle("TRUCK-4", VehicleType.TRUCK)

assert lot.find_available_spot(another_truck) is None
assert lot.find_available_spot(truck) is None  # Assuming all Large spots are occupied


# 4. Unparking closes the ticket and calculates the fee
ticket.entry_time = datetime.now() - timedelta(hours=2)
amount, closed_ticket = service.unpark_vehicle(ticket.id)

assert closed_ticket.status == TicketStatus.CLOSED
assert amount > 0


# 5. Unparking releases the spot
assert closed_ticket.parking_spot.is_available()


# 6. Closed ticket cannot be used again
result = service.unpark_vehicle(ticket.id)
assert result is None


# 7. Released spot can be reused
new_car = Vehicle("V3", VehicleType.CAR)
new_ticket = service.park_vehicle(new_car)

assert new_ticket is not None
assert new_ticket.parking_spot.is_available() is False

print("All assertions passed!")