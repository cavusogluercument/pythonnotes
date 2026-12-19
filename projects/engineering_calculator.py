"""Simple DC circuit calculator (SI units)."""
import math


def circuit(voltage: float, resistance: float) -> tuple[float, float]:
    if not math.isfinite(voltage) or not math.isfinite(resistance) or resistance <= 0:
        raise ValueError("Use finite values and positive resistance")
    current = voltage / resistance
    return current, voltage * current


if __name__ == "__main__":
    current, power = circuit(12, 6)
    print(f"Current: {current:.2f} A; Power: {power:.2f} W")
