"""Exceptions package.

Provides custom exception classes for the parking lot system.
"""

from .exceptions import (
    DuplicateRegistrationException,
    InvalidArgumentException,
    InvalidCommandException,
    InvalidSlotException,
    ParkingLotAlreadyExistsException,
    ParkingLotException,
    ParkingLotFullException,
    ParkingLotNotCreatedException,
)

__all__ = [
    "ParkingLotException",
    "InvalidCommandException",
    "InvalidArgumentException",
    "ParkingLotNotCreatedException",
    "ParkingLotAlreadyExistsException",
    "ParkingLotFullException",
    "InvalidSlotException",
    "DuplicateRegistrationException",
]
