"""Convert between common units: length, weight, temperature, speed."""
import sys

CONVERSIONS = {
    'length': {
        'km': 1000, 'm': 1, 'cm': 0.01, 'mm': 0.001,
        'mi': 1609.34, 'ft': 0.3048, 'in': 0.0254, 'yd': 0.9144,
    },
    'weight': {
        'kg': 1, 'g': 0.001, 'mg': 1e-6, 'lb': 0.453592, 'oz': 0.0283495, 't': 1000,
    },
    'speed': {
        'mph': 0.44704, 'kph': 0.277778, 'm/s': 1, 'knot': 0.514444,
    },
}


def convert_temp(value: float, from_unit: str, to_unit: str) -> float:
    to_celsius = {'c': lambda x: x, 'f': lambda x: (x - 32) * 5/9, 'k': lambda x: x - 273.15}
    from_celsius = {'c': lambda x: x, 'f': lambda x: x * 9/5 + 32, 'k': lambda x: x + 273.15}
    celsius = to_celsius[from_unit.lower()](value)
    return from_celsius[to_unit.lower()](celsius)


def convert(value: float, from_unit: str, to_unit: str) -> float:
    from_unit, to_unit = from_unit.lower(), to_unit.lower()

    if from_unit in ('c', 'f', 'k') or to_unit in ('c', 'f', 'k'):
        return convert_temp(value, from_unit, to_unit)

    for category, units in CONVERSIONS.items():
        if from_unit in units and to_unit in units:
            return value * units[from_unit] / units[to_unit]

    raise ValueError(f"Cannot convert {from_unit!r} → {to_unit!r}")


if __name__ == '__main__':
    if len(sys.argv) == 4:
        value, from_unit, to_unit = float(sys.argv[1]), sys.argv[2], sys.argv[3]
    else:
        print("Unit Converter — supported: km, m, cm, ft, in, mi, kg, g, lb, oz, mph, kph, m/s, C, F, K")
        value = float(input("Value: "))
        from_unit = input("From unit: ").strip()
        to_unit = input("To unit: ").strip()

    result = convert(value, from_unit, to_unit)
    print(f"\n  {value} {from_unit} = {result:.4f} {to_unit}\n")
