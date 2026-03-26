"""Command processor module.

Handles parsing and dispatching of user commands to the parking lot service.
Uses a dictionary-based command registry pattern.
"""

from __future__ import annotations

from ..exceptions import InvalidArgumentException, InvalidCommandException, ParkingLotFullException
from ..service.interface import ParkingLotInterface


class CommandProcessor:
    """Processes text commands and delegates to the parking lot service."""

    def __init__(self, parking_lot: ParkingLotInterface) -> None:
        """Initialize the command processor.

        Args:
            parking_lot: The parking lot service instance to delegate commands to.
        """
        self._parking_lot = parking_lot
        self._commands: dict[str, callable] = {
            "create_parking_lot": self._handle_create,
            "park": self._handle_park,
            "leave": self._handle_leave,
            "status": self._handle_status,
            "registration_numbers_for_cars_with_colour": self._handle_reg_numbers_by_color,
            "slot_numbers_for_cars_with_colour": self._handle_slot_numbers_by_color,
            "slot_number_for_registration_number": self._handle_slot_by_reg,
        }
        self._expected_args: dict[str, int] = {
            "create_parking_lot": 1,
            "park": 2,
            "leave": 1,
            "status": 0,
            "registration_numbers_for_cars_with_colour": 1,
            "slot_numbers_for_cars_with_colour": 1,
            "slot_number_for_registration_number": 1,
        }

    def execute(self, input_line: str) -> str | None:
        """Parse and execute a single command line.

        Args:
            input_line: The raw input string containing the command and arguments.

        Returns:
            The command output as a string, or None if no output is produced.

        Raises:
            InvalidCommandException: If the command is unrecognized or has wrong argument count.
        """
        line = input_line.strip()
        if not line:
            return None
        if line == "exit":
            return None

        tokens = line.split()
        command = tokens[0]
        args = tokens[1:]

        if command not in self._commands:
            raise InvalidCommandException(f"Unrecognized command: {command}")

        expected = self._expected_args[command]
        if len(args) != expected:
            raise InvalidCommandException(
                f"Invalid argument count for '{command}': expected {expected}, got {len(args)}"
            )

        return self._commands[command](args)

    def _handle_create(self, args: list[str]) -> str:
        """Handle create_parking_lot command."""
        try:
            capacity = int(args[0])
        except ValueError:
            raise InvalidArgumentException(f"Invalid capacity: '{args[0]}' is not a valid integer")
        self._parking_lot.create_parking_lot(capacity)
        return f"Created a parking lot with {capacity} slots"

    def _handle_park(self, args: list[str]) -> str:
        """Handle park command."""
        reg_number = args[0]
        color = args[1]
        try:
            slot = self._parking_lot.park(reg_number, color)
        except ParkingLotFullException:
            return "Sorry, parking lot is full"
        return f"Allocated slot number: {slot}"

    def _handle_leave(self, args: list[str]) -> str:
        """Handle leave command."""
        try:
            slot_number = int(args[0])
        except ValueError:
            raise InvalidArgumentException(f"Invalid slot number: '{args[0]}' is not a valid integer")
        self._parking_lot.leave(slot_number)
        return f"Slot number {slot_number} is free"

    def _handle_status(self, args: list[str]) -> str:
        """Handle status command."""
        status_list = self._parking_lot.get_status()
        lines = ["Slot No.\tRegistration No\tColour"]
        for slot, reg, color in status_list:
            lines.append(f"{slot}\t{reg}\t{color}")
        return "\n".join(lines)

    def _handle_reg_numbers_by_color(self, args: list[str]) -> str:
        """Handle registration_numbers_for_cars_with_colour command."""
        result = self._parking_lot.get_registration_numbers_by_color(args[0])
        if not result:
            return "Not found"
        return ", ".join(result)

    def _handle_slot_numbers_by_color(self, args: list[str]) -> str:
        """Handle slot_numbers_for_cars_with_colour command."""
        result = self._parking_lot.get_slot_numbers_by_color(args[0])
        if not result:
            return "Not found"
        return ", ".join(str(s) for s in result)

    def _handle_slot_by_reg(self, args: list[str]) -> str:
        """Handle slot_number_for_registration_number command."""
        result = self._parking_lot.get_slot_number_by_registration(args[0])
        if result is None:
            return "Not found"
        return str(result)
