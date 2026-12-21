"""
A simple calculator module with basic arithmetic operations.
"""

MIN_VALUE = -1_000_000
MAX_VALUE = 1_000_000


class InvalidInputException(Exception):
    """Exception raised when input values are outside the valid range."""


class Calculator:
    """Calculator class providing basic arithmetic operations."""

    def _check_range(self, a, b):
        """Raise InvalidInputException if a or b is outside the valid range."""
        for value in (a, b):
            if value < MIN_VALUE or value > MAX_VALUE:
                raise InvalidInputException(
                    f"Input {value} is outside [{MIN_VALUE}, {MAX_VALUE}]"
                )

    def add(self, a, b):
        """Add two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Sum of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self._check_range(a, b)
        return a + b

    def subtract(self, a, b):
        """Subtract b from a.

        Args:
            a: First number
            b: Second number

        Returns:
            Difference of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self._check_range(a, b)
        return a - b

    def multiply(self, a, b):
        """Multiply two numbers.

        Args:
            a: First number
            b: Second number

        Returns:
            Product of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self._check_range(a, b)
        return a * b

    def divide(self, a, b):
        """Divide a by b.

        Args:
            a: Numerator
            b: Denominator

        Returns:
            Quotient of a and b

        Raises:
            InvalidInputException: If any input is outside valid range
            ValueError: If b is zero
        """
        self._check_range(a, b)
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
