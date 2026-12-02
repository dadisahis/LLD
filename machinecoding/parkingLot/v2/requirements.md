ParkingSpot

spot_id, spot_type, hourly_rate, vehicle, status

is_available(), can_accommodate(), occupy(), release()

Vehicle

vehicle_number, vehicle_type

Ticket

ticket_id, vehicle, parking_spot, entry_time, exit_time, status

close()

ParkingFloor

floor_id, spots

find_available_spot(), get_available_spots()

ParkingLot

parking_lot_id, floors, entry_gates, exit_gates

find_available_spot(), get_available_spots()