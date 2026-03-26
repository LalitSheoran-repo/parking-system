"""Car model module.

Defines the Car dataclass representing a vehicle in the parking lot.
"""

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Car:
    """Immutable value object representing a car.

    Attributes:
        registration_number: The vehicle's registration number (alphanumeric and hyphens only).
        color: The color of the vehicle.
    """

    registration_number: str
    color: str

    def __post_init__(self) -> None:
        """Validate fields after initialization.

        Raises:
            ValueError: If registration_number is empty, contains invalid characters,
                        or if color is empty.
        """
        if not self.registration_number:
            raise ValueError("Registration number cannot be empty")
        if not re.match(r"^[A-Za-z0-9-]+$", self.registration_number):
            raise ValueError(
                f"Registration number '{self.registration_number}' contains invalid characters. "
                "Only alphanumeric characters and hyphens are allowed."
            )
        if not self.color:
            raise ValueError("Color cannot be empty")
