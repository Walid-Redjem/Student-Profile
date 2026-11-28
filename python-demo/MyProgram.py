"""Simple program used to demonstrate GitHub Actions."""


def greet(name):
    """Return a greeting for the given name."""
    return f"Hello, {name}!"


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


if __name__ == "__main__":
    print("Hello from GitHub Actions!")
    print(greet("Walid"))
    print(f"2 + 3 = {add(2, 3)}")
