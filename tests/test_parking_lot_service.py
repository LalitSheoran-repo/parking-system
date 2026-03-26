"""Tests for the ParkingLotService."""

import pytest

from parking_lot import ParkingLotService
from parking_lot.exceptions import (
    DuplicateRegistrationException,
    InvalidArgumentException,
    InvalidSlotException,
    ParkingLotAlreadyExistsException,
    ParkingLotFullException,
    ParkingLotNotCreatedException,
)


@pytest.fixture
def service():
    """Return a fresh ParkingLotService instance."""
    return ParkingLotService()


@pytest.fixture
def lot(service):
    """Return a ParkingLotService with a 6-slot lot already created."""
    service.create_parking_lot(6)
    return service


class TestCreateParkingLot:
    """Tests for create_parking_lot."""

    def test_successful_creation(self, service):
        service.create_parking_lot(6)
        assert service.get_status() == []

    def test_creation_capacity_one(self, service):
        service.create_parking_lot(1)
        slot = service.park("KA-01", "White")
        assert slot == 1

    def test_already_exists(self, lot):
        with pytest.raises(ParkingLotAlreadyExistsException):
            lot.create_parking_lot(3)

    def test_invalid_capacity_zero(self, service):
        with pytest.raises(InvalidArgumentException):
            service.create_parking_lot(0)

    def test_invalid_capacity_negative(self, service):
        with pytest.raises(InvalidArgumentException):
            service.create_parking_lot(-5)


class TestPark:
    """Tests for park."""

    def test_park_single_car(self, lot):
        slot = lot.park("KA-01-HH-1234", "White")
        assert slot == 1

    def test_park_fills_sequentially(self, lot):
        assert lot.park("KA-01", "White") == 1
        assert lot.park("KA-02", "White") == 2
        assert lot.park("KA-03", "White") == 3

    def test_parking_lot_full(self, service):
        service.create_parking_lot(2)
        service.park("KA-01", "White")
        service.park("KA-02", "White")
        with pytest.raises(ParkingLotFullException):
            service.park("KA-03", "White")

    def test_duplicate_registration(self, lot):
        lot.park("KA-01-HH-1234", "White")
        with pytest.raises(DuplicateRegistrationException):
            lot.park("KA-01-HH-1234", "Red")

    def test_not_created(self, service):
        with pytest.raises(ParkingLotNotCreatedException):
            service.park("KA-01", "White")


class TestLeave:
    """Tests for leave."""

    def test_leave_makes_slot_free(self, lot):
        lot.park("KA-01", "White")
        lot.leave(1)
        assert lot.get_status() == []

    def test_leave_and_repark_nearest_slot(self, lot):
        lot.park("KA-01", "White")
        lot.park("KA-02", "White")
        lot.park("KA-03", "White")
        lot.leave(1)
        lot.leave(3)
        # Slot 1 should be allocated first (nearest via min-heap)
        assert lot.park("KA-04", "Blue") == 1
        # Then slot 3
        assert lot.park("KA-05", "Blue") == 3

    def test_invalid_slot_zero(self, lot):
        with pytest.raises(InvalidSlotException):
            lot.leave(0)

    def test_invalid_slot_exceeds_capacity(self, lot):
        with pytest.raises(InvalidSlotException):
            lot.leave(7)

    def test_already_free_slot(self, lot):
        with pytest.raises(InvalidSlotException):
            lot.leave(1)

    def test_not_created(self, service):
        with pytest.raises(ParkingLotNotCreatedException):
            service.leave(1)


class TestGetStatus:
    """Tests for get_status."""

    def test_status_all_slots_filled(self, lot):
        lot.park("KA-01", "White")
        lot.park("KA-02", "Black")
        lot.park("KA-03", "Red")
        status = lot.get_status()
        assert status == [
            (1, "KA-01", "White"),
            (2, "KA-02", "Black"),
            (3, "KA-03", "Red"),
        ]

    def test_status_after_leave(self, lot):
        lot.park("KA-01", "White")
        lot.park("KA-02", "Black")
        lot.park("KA-03", "Red")
        lot.leave(2)
        status = lot.get_status()
        assert status == [
            (1, "KA-01", "White"),
            (3, "KA-03", "Red"),
        ]

    def test_status_sorted_by_slot(self, lot):
        lot.park("KA-01", "White")
        lot.park("KA-02", "Black")
        lot.park("KA-03", "Red")
        lot.leave(1)
        lot.leave(3)
        lot.park("KA-04", "Blue")  # gets slot 1
        lot.park("KA-05", "Blue")  # gets slot 3
        status = lot.get_status()
        slots = [s[0] for s in status]
        assert slots == sorted(slots)

    def test_status_empty_lot(self, lot):
        assert lot.get_status() == []


class TestGetRegistrationNumbersByColor:
    """Tests for get_registration_numbers_by_color."""

    def test_returns_correct_registrations(self, lot):
        lot.park("KA-01", "White")
        lot.park("KA-02", "Black")
        lot.park("KA-03", "White")
        result = lot.get_registration_numbers_by_color("White")
        assert result == ["KA-01", "KA-03"]

    def test_case_insensitive(self, lot):
        lot.park("KA-01", "White")
        assert lot.get_registration_numbers_by_color("white") == ["KA-01"]
        assert lot.get_registration_numbers_by_color("WHITE") == ["KA-01"]

    def test_nonexistent_color(self, lot):
        lot.park("KA-01", "White")
        assert lot.get_registration_numbers_by_color("Green") == []

    def test_after_leave(self, lot):
        lot.park("KA-01", "White")
        lot.park("KA-02", "White")
        lot.leave(1)
        result = lot.get_registration_numbers_by_color("White")
        assert result == ["KA-02"]


class TestGetSlotNumbersByColor:
    """Tests for get_slot_numbers_by_color."""

    def test_returns_sorted_slots(self, lot):
        lot.park("KA-01", "White")
        lot.park("KA-02", "Black")
        lot.park("KA-03", "White")
        result = lot.get_slot_numbers_by_color("White")
        assert result == [1, 3]

    def test_case_insensitive(self, lot):
        lot.park("KA-01", "White")
        assert lot.get_slot_numbers_by_color("white") == [1]
        assert lot.get_slot_numbers_by_color("WHITE") == [1]

    def test_nonexistent_color(self, lot):
        assert lot.get_slot_numbers_by_color("Green") == []


class TestGetSlotNumberByRegistration:
    """Tests for get_slot_number_by_registration."""

    def test_returns_correct_slot(self, lot):
        lot.park("KA-01-HH-2701", "Blue")
        assert lot.get_slot_number_by_registration("KA-01-HH-2701") == 1

    def test_nonexistent_registration(self, lot):
        assert lot.get_slot_number_by_registration("NONEXIST") is None

    def test_after_leave(self, lot):
        lot.park("KA-01", "White")
        lot.leave(1)
        assert lot.get_slot_number_by_registration("KA-01") is None
