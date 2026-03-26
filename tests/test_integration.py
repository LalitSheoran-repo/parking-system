"""End-to-end integration test.

Validates the full command sequence from the problem statement
produces the exact expected output, line by line.
"""

import os

from parking_lot import CommandProcessor, ParkingLotService

# Project root: two levels up from this test file (tests/ -> parking_lot/)
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


INPUT_COMMANDS = [
    "create_parking_lot 6",
    "park KA-01-HH-1234 White",
    "park KA-01-HH-9999 White",
    "park KA-01-BB-0001 Black",
    "park KA-01-HH-7777 Red",
    "park KA-01-HH-2701 Blue",
    "park KA-01-HH-3141 Black",
    "leave 4",
    "status",
    "park KA-01-P-333 White",
    "park DL-12-AA-9999 White",
    "registration_numbers_for_cars_with_colour White",
    "slot_numbers_for_cars_with_colour White",
    "slot_number_for_registration_number KA-01-HH-3141",
    "slot_number_for_registration_number MH-04-AY-1111",
]

EXPECTED_OUTPUT_LINES = [
    "Created a parking lot with 6 slots",
    "Allocated slot number: 1",
    "Allocated slot number: 2",
    "Allocated slot number: 3",
    "Allocated slot number: 4",
    "Allocated slot number: 5",
    "Allocated slot number: 6",
    "Slot number 4 is free",
    "Slot No.\tRegistration No\tColour",
    "1\tKA-01-HH-1234\tWhite",
    "2\tKA-01-HH-9999\tWhite",
    "3\tKA-01-BB-0001\tBlack",
    "5\tKA-01-HH-2701\tBlue",
    "6\tKA-01-HH-3141\tBlack",
    "Allocated slot number: 4",
    "Sorry, parking lot is full",
    "KA-01-HH-1234, KA-01-HH-9999, KA-01-P-333",
    "1, 2, 4",
    "6",
    "Not found",
]


class TestEndToEnd:
    """Full end-to-end test against the problem statement."""

    def test_exact_output_matches_spec(self):
        service = ParkingLotService()
        processor = CommandProcessor(service)

        actual_lines = []
        for command in INPUT_COMMANDS:
            result = processor.execute(command)
            if result is not None:
                actual_lines.extend(result.split("\n"))

        assert len(actual_lines) == len(EXPECTED_OUTPUT_LINES), (
            f"Expected {len(EXPECTED_OUTPUT_LINES)} output lines, got {len(actual_lines)}"
        )

        for i, (actual, expected) in enumerate(zip(actual_lines, EXPECTED_OUTPUT_LINES)):
            assert actual == expected, (
                f"Line {i + 1} mismatch:\n"
                f"  Expected: {expected!r}\n"
                f"  Actual:   {actual!r}"
            )

    def test_file_mode_via_subprocess(self, tmp_path):
        """Test the full application via subprocess in file mode."""
        import subprocess

        input_file = tmp_path / "input.txt"
        input_file.write_text("\n".join(INPUT_COMMANDS) + "\n")

        result = subprocess.run(
            ["python3", "main.py", str(input_file)],
            capture_output=True,
            text=True,
            cwd=PROJECT_ROOT,
        )

        assert result.returncode == 0
        actual_lines = result.stdout.strip().split("\n")

        assert len(actual_lines) == len(EXPECTED_OUTPUT_LINES), (
            f"Expected {len(EXPECTED_OUTPUT_LINES)} output lines, got {len(actual_lines)}"
        )

        for i, (actual, expected) in enumerate(zip(actual_lines, EXPECTED_OUTPUT_LINES)):
            assert actual == expected, (
                f"Line {i + 1} mismatch:\n"
                f"  Expected: {expected!r}\n"
                f"  Actual:   {actual!r}"
            )

    def test_file_not_found(self):
        """Test that missing file produces error and non-zero exit."""
        import subprocess

        result = subprocess.run(
            ["python3", "main.py", "nonexistent_file.txt"],
            capture_output=True,
            text=True,
            cwd=PROJECT_ROOT,
        )

        assert result.returncode == 1
        assert "not found" in result.stdout.lower()

    def test_exit_command_stops_processing(self, tmp_path):
        """Test that exit stops further command processing in file mode."""
        import subprocess

        input_file = tmp_path / "input.txt"
        input_file.write_text(
            "create_parking_lot 3\n"
            "park KA-01 White\n"
            "exit\n"
            "park KA-02 Black\n"
        )

        result = subprocess.run(
            ["python3", "main.py", str(input_file)],
            capture_output=True,
            text=True,
            cwd=PROJECT_ROOT,
        )

        assert result.returncode == 0
        lines = result.stdout.strip().split("\n")
        assert len(lines) == 2
        assert lines[0] == "Created a parking lot with 3 slots"
        assert lines[1] == "Allocated slot number: 1"
