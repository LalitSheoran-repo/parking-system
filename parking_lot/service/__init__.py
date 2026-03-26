"""Service package.

Provides the parking lot service interface and implementation.
"""

from .interface import ParkingLotInterface
from .parking_lot_service import ParkingLotService

__all__ = ["ParkingLotInterface", "ParkingLotService"]
