"""Main entry point for the parking lot application.

Provides the ParkingLotApp class that supports both file-based
and interactive (REPL) modes of operation.
"""

import sys

from parking_lot import CommandProcessor, ParkingLotService
from parking_lot.exceptions import ParkingLotException


class ParkingLotApp:
    """Application controller for the parking lot system."""

    def __init__(self) -> None:
        service = ParkingLotService()
        self._processor = CommandProcessor(service)

    def run_file(self, filepath: str) -> None:
        """Process commands from a file.

        Reads the file line by line and executes each command.
        On any ParkingLotException, prints the error and exits with code 1.

        Args:
            filepath: Path to the input file containing commands.
        """
        try:
            with open(filepath) as f:
                for line in f:
                    if self._process_command(line):
                        return
        except FileNotFoundError:
            print(f"Error: File '{filepath}' not found")
            sys.exit(1)
        except ParkingLotException as e:
            print(e.message)
            sys.exit(1)

    def run_interactive(self) -> None:
        """Run an interactive REPL loop.

        Reads commands from stdin. On ParkingLotException, prints
        the error and continues. Handles EOF and keyboard interrupt gracefully.
        """
        try:
            while True:
                try:
                    line = input()
                    if self._process_command(line):
                        break
                except ParkingLotException as e:
                    print(e.message)
        except (EOFError, KeyboardInterrupt):
            return

    def _process_command(self, line: str) -> bool:
        """Execute a single command line.

        Args:
            line: The raw input line.

        Returns:
            True if the command is "exit" (caller should stop), False otherwise.
        """
        stripped = line.strip()
        if stripped == "exit":
            return True
        result = self._processor.execute(line)
        if result is not None:
            print(result)
        return False


if __name__ == "__main__":
    app = ParkingLotApp()
    if len(sys.argv) > 1:
        app.run_file(sys.argv[1])
    else:
        app.run_interactive()
