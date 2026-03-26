"""Custom exception hierarchy for the parking lot system.

Defines all domain-specific exceptions used throughout the application.
"""


class ParkingLotException(Exception):
    """Base exception for all parking lot related errors."""

    def __init__(self, message: str = "A parking lot error occurred") -> None:
        self.message = message
        super().__init__(self.message)


class InvalidCommandException(ParkingLotException):
    """Raised when an unknown command is issued or wrong argument count is provided."""

    def __init__(self, message: str = "Invalid command") -> None:
        super().__init__(message)


class InvalidArgumentException(ParkingLotException):
    """Raised when a non-positive integer or bad registration format is provided."""

    def __init__(self, message: str = "Invalid argument") -> None:
        super().__init__(message)


class ParkingLotNotCreatedException(ParkingLotException):
    """Raised when any command runs before create_parking_lot has been called."""

    def __init__(self, message: str = "Parking lot has not been created yet") -> None:
        super().__init__(message)


class ParkingLotAlreadyExistsException(ParkingLotException):
    """Raised when create_parking_lot is called but a parking lot already exists."""

    def __init__(self, message: str = "Parking lot already exists") -> None:
        super().__init__(message)


class ParkingLotFullException(ParkingLotException):
    """Raised when park() is called but no available slots remain."""

    def __init__(self, message: str = "Sorry, parking lot is full") -> None:
        super().__init__(message)


class InvalidSlotException(ParkingLotException):
    """Raised when a slot number is out of range or already free."""

    def __init__(self, message: str = "Invalid slot number") -> None:
        super().__init__(message)


class DuplicateRegistrationException(ParkingLotException):
    """Raised when a car with the same registration number is already parked."""

    def __init__(self, message: str = "Car with this registration number is already parked") -> None:
        super().__init__(message)
