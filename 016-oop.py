"""Object-oriented programming / Nesne yönelimli programlama."""
from dataclasses import dataclass


@dataclass
class Rectangle:
    width: float
    height: float

    def __post_init__(self) -> None:
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Dimensions must be positive")

    def area(self) -> float:
        return self.width * self.height


if __name__ == "__main__":
    print(Rectangle(4, 5).area())
