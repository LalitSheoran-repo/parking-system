"""Abstract interface for the parking lot service.

Defines the contract that any parking lot implementation must fulfill.
"""

from __future__ import annotations

from abc import ABC, abstractmethod


class ParkingLotInterface(ABC):
    """Abstract base class defining the parking lot service contract."""

    @abstractmethod
    def create_parking_lot(self, capacity: int) -> None:
        """Create a parking lot with the given number of slots.

        Args:
            capacity: The total number of parking slots to create. Must be positive.

        Raises:
            ParkingLotAlreadyExistsException: If a parking lot has already been created.
            InvalidArgumentException: If capacity is not a positive integer.
        """

    @abstractmethod
    def park(self, registration_number: str, color: str) -> int:
        """Park a car in the nearest available slot to the entry.

        Args:
            registration_number: The vehicle's registration number.
            color: The color of the vehicle.

        Returns:
            The allocated slot number.

        Raises:
            ParkingLotNotCreatedException: If parking lot has not been created.
            ParkingLotFullException: If no slots are available.
            DuplicateRegistrationException: If a car with this registration is already parked.
        """

    @abstractmethod
    def leave(self, slot_number: int) -> None:
        """Free a parking slot by slot number.

        Args:
            slot_number: The slot number to vacate.

        Raises:
            ParkingLotNotCreatedException: If parking lot has not been created.
            InvalidSlotException: If the slot number is out of range or already free.
        """

    @abstractmethod
    def get_status(self) -> list[tuple[int, str, str]]:
        """Get the current status of all occupied slots.

        Returns:
            A list of tuples (slot_number, registration_number, color)
            sorted by slot number in ascending order.

        Raises:
            ParkingLotNotCreatedException: If parking lot has not been created.
        """

    @abstractmethod
    def get_registration_numbers_by_color(self, color: str) -> list[str]:
        """Get all registration numbers of cars with the given color.

        Args:
            color: The color to search for (case-insensitive).

        Returns:
            A list of registration numbers of cars matching the given color.

        Raises:
            ParkingLotNotCreatedException: If parking lot has not been created.
        """

    @abstractmethod
    def get_slot_numbers_by_color(self, color: str) -> list[int]:
        """Get all slot numbers containing cars of the given color.

        Args:
            color: The color to search for (case-insensitive).

        Returns:
            A list of slot numbers sorted in ascending order.

        Raises:
            ParkingLotNotCreatedException: If parking lot has not been created.
        """

    @abstractmethod
    def get_slot_number_by_registration(self, registration_number: str) -> int | None:
        """Get the slot number for a car with the given registration number.

        Args:
            registration_number: The registration number to search for.

        Returns:
            The slot number if found, or None if not found.

        Raises:
            ParkingLotNotCreatedException: If parking lot has not been created.
        """
