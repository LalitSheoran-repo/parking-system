"""Tests for the Car dataclass."""

import pytest

from parking_lot.models import Car


class TestCar:
    """Tests for Car creation and validation."""

    def test_valid_car_creation(self):
        car = Car("KA-01-HH-1234", "White")
        assert car.registration_number == "KA-01-HH-1234"
        assert car.color == "White"

    def test_car_is_frozen(self):
        car = Car("KA-01-HH-1234", "White")
        with pytest.raises(AttributeError):
            car.color = "Red"
        with pytest.raises(AttributeError):
            car.registration_number = "XX"

    def test_car_equality(self):
        car1 = Car("KA-01-HH-1234", "White")
        car2 = Car("KA-01-HH-1234", "White")
        assert car1 == car2

    def test_car_inequality(self):
        car1 = Car("KA-01-HH-1234", "White")
        car2 = Car("KA-01-HH-1234", "Black")
        assert car1 != car2

    def test_invalid_registration_empty(self):
        with pytest.raises(ValueError, match="cannot be empty"):
            Car("", "White")

    def test_invalid_registration_special_characters(self):
        with pytest.raises(ValueError, match="invalid characters"):
            Car("KA@01", "White")

    def test_invalid_registration_spaces(self):
        with pytest.raises(ValueError, match="invalid characters"):
            Car("KA 01", "White")

    def test_invalid_color_empty(self):
        with pytest.raises(ValueError, match="cannot be empty"):
            Car("KA-01-HH-1234", "")

    def test_valid_registration_alphanumeric_and_hyphens(self):
        car = Car("ABC-123-XYZ", "Blue")
        assert car.registration_number == "ABC-123-XYZ"

    def test_valid_registration_no_hyphens(self):
        car = Car("ABC123", "Red")
        assert car.registration_number == "ABC123"
