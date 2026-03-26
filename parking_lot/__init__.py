"""Parking lot management system.

A command-line parking lot management application that supports
creating parking lots, parking and removing cars, and querying
by color or registration number.
"""

from .commands import CommandProcessor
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
from .models import Car
from .service import ParkingLotInterface, ParkingLotService

__all__ = [
    "Car",
    "ParkingLotException",
    "InvalidCommandException",
    "InvalidArgumentException",
    "ParkingLotNotCreatedException",
    "ParkingLotAlreadyExistsException",
    "ParkingLotFullException",
    "InvalidSlotException",
    "DuplicateRegistrationException",
    "ParkingLotInterface",
    "ParkingLotService",
    "CommandProcessor",
]
