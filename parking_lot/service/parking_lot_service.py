"""Parking lot service implementation.

Provides the concrete implementation of the ParkingLotInterface
with min-heap based slot allocation and secondary index lookups.
"""

from __future__ import annotations

import heapq

from ..exceptions import (
    DuplicateRegistrationException,
    InvalidArgumentException,
    InvalidSlotException,
    ParkingLotAlreadyExistsException,
    ParkingLotFullException,
    ParkingLotNotCreatedException,
)
from ..models import Car
from .interface import ParkingLotInterface


class ParkingLotService(ParkingLotInterface):
    """Concrete implementation of the parking lot service."""

    def __init__(self) -> None:
        self._capacity: int | None = None
        self._slots: dict[int, Car] = {}
        self._available_slots: list[int] = []
        self._reg_to_slot: dict[str, int] = {}
        self._color_to_regs: dict[str, set[str]] = {}
        self._is_created: bool = False

    def _check_lot_created(self) -> None:
        """Raise ParkingLotNotCreatedException if lot has not been initialized."""
        if not self._is_created:
            raise ParkingLotNotCreatedException()

    def create_parking_lot(self, capacity: int) -> None:
        """Create a parking lot with the given number of slots."""
        if self._is_created:
            raise ParkingLotAlreadyExistsException()
        if capacity <= 0:
            raise InvalidArgumentException("Invalid capacity: must be a positive integer")
        self._capacity = capacity
        self._available_slots = list(range(1, capacity + 1))
        heapq.heapify(self._available_slots)
        self._is_created = True

    def park(self, registration_number: str, color: str) -> int:
        """Park a car in the nearest available slot to the entry."""
        self._check_lot_created()
        if registration_number in self._reg_to_slot:
            raise DuplicateRegistrationException()
        if not self._available_slots:
            raise ParkingLotFullException()
        slot_number = heapq.heappop(self._available_slots)
        car = Car(registration_number, color)
        self._slots[slot_number] = car
        self._reg_to_slot[registration_number] = slot_number
        color_key = color.lower()
        if color_key not in self._color_to_regs:
            self._color_to_regs[color_key] = set()
        self._color_to_regs[color_key].add(registration_number)
        return slot_number

    def leave(self, slot_number: int) -> None:
        """Free a parking slot by slot number."""
        self._check_lot_created()
        if slot_number < 1 or slot_number > self._capacity:
            raise InvalidSlotException(f"Slot number {slot_number} is out of range")
        if slot_number not in self._slots:
            raise InvalidSlotException(f"Slot number {slot_number} is already free")
        car = self._slots[slot_number]
        del self._slots[slot_number]
        del self._reg_to_slot[car.registration_number]
        color_key = car.color.lower()
        self._color_to_regs[color_key].discard(car.registration_number)
        if not self._color_to_regs[color_key]:
            del self._color_to_regs[color_key]
        heapq.heappush(self._available_slots, slot_number)

    def get_status(self) -> list[tuple[int, str, str]]:
        """Get the current status of all occupied slots."""
        self._check_lot_created()
        return sorted(
            (slot, car.registration_number, car.color)
            for slot, car in self._slots.items()
        )

    def get_registration_numbers_by_color(self, color: str) -> list[str]:
        """Get all registration numbers of cars with the given color."""
        self._check_lot_created()
        regs = self._color_to_regs.get(color.lower(), set())
        return sorted(regs, key=lambda r: self._reg_to_slot[r])

    def get_slot_numbers_by_color(self, color: str) -> list[int]:
        """Get all slot numbers containing cars of the given color."""
        self._check_lot_created()
        regs = self._color_to_regs.get(color.lower(), set())
        return sorted(self._reg_to_slot[r] for r in regs)

    def get_slot_number_by_registration(self, registration_number: str) -> int | None:
        """Get the slot number for a car with the given registration number."""
        self._check_lot_created()
        return self._reg_to_slot.get(registration_number, None)
