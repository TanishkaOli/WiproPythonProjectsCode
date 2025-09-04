class Booking:
    def __init__(self, booking_id, customer_name, distance_km):
        self.booking_id = booking_id
        self.customer_name = customer_name
        self.distance_km = distance_km
    
    def calculate_base_fare(self):
        return self.distance_km * 2

class BusBooking(Booking):
    def __init__(self, booking_id, customer_name, distance_km, seat_type):
        super().__init__(booking_id, customer_name, distance_km)
        self.seat_type = seat_type.lower()
    
    def calculate_fare(self):
        fare = self.calculate_base_fare()
        
        if self.seat_type == "sleeper":
            fare += fare * 0.10
        
        if self.distance_km > 100:
            fare += 0.5 * self.distance_km
        
        return round(fare, 2)

class TrainBooking(Booking):
    def __init__(self, booking_id, customer_name, distance_km, class_type):
        super().__init__(booking_id, customer_name, distance_km)
        self.class_type = class_type.lower()
    
    def calculate_fare(self):
        fare = self.calculate_base_fare()
        
        if self.class_type == "first":
            fare += fare * 0.20
        
        if self.class_type == "ac":
            fare += fare * 0.50
        
        if self.distance_km > 200:
            fare -= fare * 0.10
        
        return round(fare, 2)

def main():
    bus_booking = BusBooking("B001", "Ramesh", 150, "Sleeper")
    print(f"Bus Booking Fare: Rs. {bus_booking.calculate_fare():.2f}")

    train_booking = TrainBooking("T001", "Ramesh", 250, "AC")
    print(f"Train Booking Fare: Rs. {train_booking.calculate_fare():.2f}")

# ---------------------- TESTS ----------------------

import pytest

def test_bus_booking_sleeper_above_100km():
    b = BusBooking("B002", "Alice", 150, "Sleeper")
    # Base fare: 150*2=300, +10% = 330, + (0.5*150=75) total 405
    assert b.calculate_fare() == 405.00

def test_bus_booking_non_sleeper_below_100km():
    b = BusBooking("B003", "Bob", 90, "Seater")
    # Base fare: 90*2=180, no 10% add, no distance add, total 180
    assert b.calculate_fare() == 180.00

def test_train_booking_first_above_200km():
    t = TrainBooking("T002", "Carol", 250, "First")
    # Base fare: 250*2=500, +20% = 600, -10% = 540
    assert t.calculate_fare() == 540.00

def test_train_booking_ac_below_200km():
    t = TrainBooking("T003", "Dave", 150, "AC")
    # Base fare: 150*2=300, +50% = 450, distance<200 no discount, total 450
    assert t.calculate_fare() == 450.00

def test_train_booking_regular_class_above_200km():
    t = TrainBooking("T004", "Eve", 300, "Sleeper")  # Not first or ac, so no add
    # Base fare: 300*2=600, no add, -10% = 540
    assert t.calculate_fare() == 540.00

def test_train_booking_first_and_ac():
    # If both class types are given incorrectly, only first or ac expected
    # Here "first ac" is invalid, treat as "first ac" string so no add:
    t = TrainBooking("T005", "Frank", 100, "first ac")
    # Base fare: 100*2=200, no matching class type, no add or discount
    assert t.calculate_fare() == 200.00

if __name__ == "__main__":
    main()
