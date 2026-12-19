"""DC circuit calculations with input validation (SI units)."""
import math


def circuit(voltage: float, resistance: float) -> tuple[float, float]:
    """Return (current in amperes, power in watts)."""
    if not math.isfinite(voltage) or not math.isfinite(resistance) or resistance <= 0:
        raise ValueError("Voltage must be finite and resistance must be finite and positive")
    current = voltage / resistance
    return current, voltage * current


def parallel_resistance(*resistances: float) -> float:
    """Calculate equivalent resistance for parallel resistors."""
    if not resistances or any(not math.isfinite(r) or r <= 0 for r in resistances):
        raise ValueError("Provide one or more finite positive resistances")
    return 1 / sum(1 / r for r in resistances)


def voltage_divider(input_voltage: float, r1: float, r2: float) -> float:
    """Return output voltage across r2 in a two-resistor divider."""
    if not all(math.isfinite(v) for v in (input_voltage, r1, r2)) or r1 <= 0 or r2 <= 0:
        raise ValueError("All values must be finite and resistances positive")
    return input_voltage * r2 / (r1 + r2)


if __name__ == "__main__":
    current, power = circuit(12, 6)
    print(f"Current: {current:.2f} A; Power: {power:.2f} W")
    print(f"Parallel equivalent: {parallel_resistance(6, 3):.2f} ohm")
    print(f"Divider output: {voltage_divider(12, 1000, 1000):.2f} V")
