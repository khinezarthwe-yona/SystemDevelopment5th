"""
Test suite for the Calculator class.
"""

import pytest

from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.subtract(10, 3)

        # Assert
        assert result == 7

    def test_subtract_negative_result(self):
        """Test subtracting a bigger number gives a negative result."""
        calc = Calculator()
        assert calc.subtract(3, 10) == -7

    def test_subtract_negative_numbers(self):
        """Test subtracting negative numbers."""
        calc = Calculator()
        assert calc.subtract(-5, -3) == -2

    def test_subtract_floats(self):
        """Test subtracting floating point numbers."""
        calc = Calculator()
        assert calc.subtract(5.5, 2.25) == pytest.approx(3.25)


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.multiply(4, 5)

        # Assert
        assert result == 20

    def test_multiply_by_zero(self):
        """Test multiplying by zero."""
        calc = Calculator()
        assert calc.multiply(7, 0) == 0

    def test_multiply_negative_numbers(self):
        """Test multiplying a negative and a positive number."""
        calc = Calculator()
        assert calc.multiply(-3, 4) == -12

    def test_multiply_floats(self):
        """Test multiplying floating point numbers."""
        calc = Calculator()
        assert calc.multiply(2.5, 4) == pytest.approx(10.0)


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.divide(10, 2)

        # Assert
        assert result == 5.0

    def test_divide_with_remainder(self):
        """Test division that does not give a whole number."""
        calc = Calculator()
        assert calc.divide(7, 2) == 3.5

    def test_divide_negative_numbers(self):
        """Test dividing a negative number."""
        calc = Calculator()
        assert calc.divide(-9, 3) == -3.0

    def test_divide_by_zero(self):
        """Test dividing by zero raises ValueError."""
        calc = Calculator()
        with pytest.raises(ValueError, match="^Cannot divide by zero$"):
            calc.divide(5, 0)


class TestInputRange:
    """Tests for the valid input range [-1,000,000, 1,000,000]."""

    @pytest.mark.parametrize("method", ["add", "subtract", "multiply", "divide"])
    def test_max_value_is_allowed(self, method):
        """Test 1,000,000 is still a valid input."""
        calc = Calculator()
        getattr(calc, method)(1_000_000, 1)
        getattr(calc, method)(1, 1_000_000)

    @pytest.mark.parametrize("method", ["add", "subtract", "multiply", "divide"])
    def test_min_value_is_allowed(self, method):
        """Test -1,000,000 is still a valid input."""
        calc = Calculator()
        getattr(calc, method)(-1_000_000, 1)
        getattr(calc, method)(1, -1_000_000)

    @pytest.mark.parametrize("method", ["add", "subtract", "multiply", "divide"])
    @pytest.mark.parametrize("value", [1_000_001, -1_000_001])
    def test_first_input_out_of_range(self, method, value):
        """Test an out-of-range first input raises InvalidInputException."""
        calc = Calculator()
        with pytest.raises(InvalidInputException, match="outside"):
            getattr(calc, method)(value, 1)

    @pytest.mark.parametrize("method", ["add", "subtract", "multiply", "divide"])
    @pytest.mark.parametrize("value", [1_000_001, -1_000_001])
    def test_second_input_out_of_range(self, method, value):
        """Test an out-of-range second input raises InvalidInputException."""
        calc = Calculator()
        with pytest.raises(InvalidInputException, match="outside"):
            getattr(calc, method)(1, value)

    def test_error_message_shows_the_range(self):
        """Test the error message tells the value and the valid range."""
        calc = Calculator()
        with pytest.raises(InvalidInputException) as error:
            calc.add(2_000_000, 1)
        assert str(error.value) == "Input 2000000 is outside [-1000000, 1000000]"

    def test_divide_by_zero_with_out_of_range_numerator(self):
        """Test the range is checked before the zero check."""
        calc = Calculator()
        with pytest.raises(InvalidInputException):
            calc.divide(1_000_001, 0)
