"""Tests for the CommandProcessor."""

import pytest

from parking_lot import CommandProcessor, ParkingLotService
from parking_lot.exceptions import InvalidCommandException


@pytest.fixture
def processor():
    """Return a CommandProcessor with a fresh ParkingLotService."""
    return CommandProcessor(ParkingLotService())


class TestCommandProcessor:
    """Tests for command parsing and output formatting."""

    def test_create_parking_lot(self, processor):
        result = processor.execute("create_parking_lot 6")
        assert result == "Created a parking lot with 6 slots"

    def test_park(self, processor):
        processor.execute("create_parking_lot 6")
        result = processor.execute("park KA-01-HH-1234 White")
        assert result == "Allocated slot number: 1"

    def test_park_when_full(self, processor):
        processor.execute("create_parking_lot 1")
        processor.execute("park KA-01 White")
        result = processor.execute("park KA-02 White")
        assert result == "Sorry, parking lot is full"

    def test_leave(self, processor):
        processor.execute("create_parking_lot 6")
        processor.execute("park KA-01-HH-1234 White")
        result = processor.execute("leave 1")
        assert result == "Slot number 1 is free"

    def test_status(self, processor):
        processor.execute("create_parking_lot 6")
        processor.execute("park KA-01-HH-1234 White")
        processor.execute("park KA-01-HH-9999 White")
        result = processor.execute("status")
        lines = result.split("\n")
        assert lines[0] == "Slot No.\tRegistration No\tColour"
        assert lines[1] == "1\tKA-01-HH-1234\tWhite"
        assert lines[2] == "2\tKA-01-HH-9999\tWhite"

    def test_registration_numbers_by_color(self, processor):
        processor.execute("create_parking_lot 6")
        processor.execute("park KA-01-HH-1234 White")
        processor.execute("park KA-01-HH-9999 White")
        processor.execute("park KA-01-BB-0001 Black")
        result = processor.execute("registration_numbers_for_cars_with_colour White")
        assert result == "KA-01-HH-1234, KA-01-HH-9999"

    def test_slot_numbers_by_color(self, processor):
        processor.execute("create_parking_lot 6")
        processor.execute("park KA-01-HH-1234 White")
        processor.execute("park KA-01-BB-0001 Black")
        processor.execute("park KA-01-HH-9999 White")
        result = processor.execute("slot_numbers_for_cars_with_colour White")
        assert result == "1, 3"

    def test_slot_by_registration(self, processor):
        processor.execute("create_parking_lot 6")
        processor.execute("park KA-01-HH-1234 White")
        result = processor.execute("slot_number_for_registration_number KA-01-HH-1234")
        assert result == "1"

    def test_slot_by_registration_not_found(self, processor):
        processor.execute("create_parking_lot 6")
        result = processor.execute("slot_number_for_registration_number INVALID")
        assert result == "Not found"

    def test_empty_line(self, processor):
        assert processor.execute("") is None
        assert processor.execute("   ") is None

    def test_exit(self, processor):
        assert processor.execute("exit") is None

    def test_unknown_command(self, processor):
        with pytest.raises(InvalidCommandException, match="Unrecognized command"):
            processor.execute("fly KA-01")

    def test_wrong_arg_count(self, processor):
        with pytest.raises(InvalidCommandException, match="Invalid argument count"):
            processor.execute("park KA-01")

    def test_wrong_arg_count_extra(self, processor):
        with pytest.raises(InvalidCommandException, match="Invalid argument count"):
            processor.execute("leave 1 2")


class TestCommandProcessorIntegration:
    """Integration test running the exact problem statement example."""

    def test_problem_statement_example(self, processor):
        commands_and_expected = [
            ("create_parking_lot 6", "Created a parking lot with 6 slots"),
            ("park KA-01-HH-1234 White", "Allocated slot number: 1"),
            ("park KA-01-HH-9999 White", "Allocated slot number: 2"),
            ("park KA-01-BB-0001 Black", "Allocated slot number: 3"),
            ("park KA-01-HH-7777 Red", "Allocated slot number: 4"),
            ("park KA-01-HH-2701 Blue", "Allocated slot number: 5"),
            ("park KA-01-HH-3141 Black", "Allocated slot number: 6"),
            ("leave 4", "Slot number 4 is free"),
            (
                "status",
                "Slot No.\tRegistration No\tColour\n"
                "1\tKA-01-HH-1234\tWhite\n"
                "2\tKA-01-HH-9999\tWhite\n"
                "3\tKA-01-BB-0001\tBlack\n"
                "5\tKA-01-HH-2701\tBlue\n"
                "6\tKA-01-HH-3141\tBlack",
            ),
            ("park KA-01-P-333 White", "Allocated slot number: 4"),
            ("park DL-12-AA-9999 White", "Sorry, parking lot is full"),
            (
                "registration_numbers_for_cars_with_colour White",
                "KA-01-HH-1234, KA-01-HH-9999, KA-01-P-333",
            ),
            ("slot_numbers_for_cars_with_colour White", "1, 2, 4"),
            ("slot_number_for_registration_number KA-01-HH-3141", "6"),
            ("slot_number_for_registration_number MH-04-AY-1111", "Not found"),
        ]

        for command, expected in commands_and_expected:
            result = processor.execute(command)
            assert result == expected, (
                f"Command: {command}\nExpected: {expected!r}\nGot: {result!r}"
            )
