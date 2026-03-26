# Parking Lot Management System

A command-line parking lot management application built with Python. The system supports creating a parking lot, parking and removing cars, and querying vehicles by color or registration number.

## Prerequisites

- Python 3.10+
- pytest (for running tests)

## Setup

```bash
$ bin/setup
```

This verifies Python 3 is installed and runs the test suite.

## Usage

### File Mode

Process commands from an input file:

```bash
$ bin/parking_lot <input_file>
```

### Interactive Mode

Start an interactive REPL session:

```bash
$ bin/parking_lot
```

Type `exit` or press `Ctrl+D` to quit.

## Supported Commands

| Command | Description |
|---|---|
| `create_parking_lot <capacity>` | Create a parking lot with the given number of slots |
| `park <registration_number> <color>` | Park a car in the nearest available slot |
| `leave <slot_number>` | Free a parking slot |
| `status` | Display all occupied slots |
| `registration_numbers_for_cars_with_colour <color>` | List registration numbers by color |
| `slot_numbers_for_cars_with_colour <color>` | List slot numbers by color |
| `slot_number_for_registration_number <reg_number>` | Find slot by registration number |
| `exit` | Exit the application |

## Example

Input:
```
create_parking_lot 6
park KA-01-HH-1234 White
park KA-01-HH-9999 White
park KA-01-BB-0001 Black
park KA-01-HH-7777 Red
park KA-01-HH-2701 Blue
park KA-01-HH-3141 Black
leave 4
status
park KA-01-P-333 White
park DL-12-AA-9999 White
registration_numbers_for_cars_with_colour White
slot_numbers_for_cars_with_colour White
slot_number_for_registration_number KA-01-HH-3141
slot_number_for_registration_number MH-04-AY-1111
```

Output:
```
Created a parking lot with 6 slots
Allocated slot number: 1
Allocated slot number: 2
Allocated slot number: 3
Allocated slot number: 4
Allocated slot number: 5
Allocated slot number: 6
Slot number 4 is free
Slot No.    Registration No    Colour
1    KA-01-HH-1234    White
2    KA-01-HH-9999    White
3    KA-01-BB-0001    Black
5    KA-01-HH-2701    Blue
6    KA-01-HH-3141    Black
Allocated slot number: 4
Sorry, parking lot is full
KA-01-HH-1234, KA-01-HH-9999, KA-01-P-333
1, 2, 4
6
Not found
```

## Project Structure

```
parking_lot/
├── parking_lot/                  # Main Python package
│   ├── __init__.py               # Re-exports key classes
│   ├── models/
│   │   ├── __init__.py
│   │   └── car.py                # Car dataclass (immutable value object)
│   ├── exceptions/
│   │   ├── __init__.py
│   │   └── exceptions.py         # Custom exception hierarchy
│   ├── service/
│   │   ├── __init__.py
│   │   ├── interface.py          # Abstract base class (ParkingLotInterface)
│   │   └── parking_lot_service.py  # Core business logic
│   └── commands/
│       ├── __init__.py
│       └── command_processor.py  # Command parsing and dispatch
├── tests/
│   ├── __init__.py
│   ├── test_car.py
│   ├── test_parking_lot_service.py
│   ├── test_command_processor.py
│   └── test_integration.py
├── bin/
│   ├── setup                     # Setup and test runner script
│   └── parking_lot               # Application runner script
├── main.py                       # Entry point (file + interactive modes)
└── README.md
```

## Design Decisions

### Layered Architecture

The system is organized into distinct layers — models, exceptions, service, and commands — each with a single responsibility. This separation makes the codebase easy to navigate, test, and extend.

### Min-Heap for Nearest Slot Allocation

Available slots are managed with a min-heap (`heapq`), ensuring the nearest slot to the entry is always allocated in O(log n) time. Freeing a slot pushes it back into the heap.

### Secondary Indexes for O(1) Lookups

Two secondary indexes — `registration_number → slot_number` and `color → set(registration_numbers)` — enable constant-time lookups for queries by registration or color, avoiding full scans of the slot map.

### Command Pattern for Extensibility

The `CommandProcessor` uses a dictionary registry mapping command strings to handler methods. Adding a new command requires only a new handler method and a registry entry — no conditional logic changes.

### Custom Exception Hierarchy

All domain exceptions inherit from `ParkingLotException`, allowing callers to catch all domain errors uniformly while still distinguishing specific cases. Each exception provides a sensible default message.

## Testing

Run the full test suite:

```bash
$ python3 -m pytest tests/ -v
```

Or use the setup script:

```bash
$ bin/setup
```
