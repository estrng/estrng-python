def add(n1: float, n2: float) -> float:
    """Add two numbers."""
    return n1 + n2


def subtract(n1: float, n2: float) -> float:
    """Subtract two numbers."""
    return n1 - n2


def multiply(n1: float, n2: float) -> float:
    """Multiply two numbers."""
    return n1 * n2


def divide(n1: float, n2: float) -> float:
    """Divide two numbers."""
    if n2 == 0:
        raise ValueError("Cannot divide by zero.")
    return n1 / n2


def percentage(n1: float, n2: float) -> float:
    """Calculate the percentage of n1 with respect to n2."""
    if n2 == 0:
        raise ValueError("Cannot calculate percentage with zero as the second number.")

    return (n1 * n2) / 100


def power(n1: float, n2: float) -> float:
    """Calculate n1 raised to the power of n2."""
    return n1**n2


def square_root(n: float) -> float:
    """Calculate the square root of a number."""
    if n < 0:
        raise ValueError("Cannot calculate square root of a negative number.")
    return n**0.5
