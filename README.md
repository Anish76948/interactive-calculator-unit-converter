# Interactive Calculator & Unit Converter

A beginner-friendly, menu-driven Python CLI program that performs basic arithmetic, unit conversions, and reference currency conversions while validating user input safely without crashing.

## Features

- **Basic Arithmetic**: Addition (`+`), Subtraction (`-`), Multiplication (`*`), and Division (`/`) with safe zero-division handling.
- **Unit Conversions**:
  - Distance: Kilometers ↔ Miles (`1 km = 0.621371 miles`)
  - Temperature: Celsius ↔ Fahrenheit (`F = C * 9/5 + 32`)
  - Mass: Kilograms ↔ Pounds (`1 kg = 2.20462 pounds`)
- **Currency Conversion**: Offline reference conversions among `USD`, `INR`, `EUR`, `GBP`, and `JPY` stored in a single dictionary (`CURRENCY_RATES_PER_USD`).
- **Input Validation**: Uses `while` loops and `try/except ValueError` (never `eval()`) so text, empty inputs, negative values, or division by zero never crash the program.

## Requirements

- Python 3.10 or newer (standard library only, no third-party packages required)

## How to Run

```bash
python calculator.py
```

## Running Tests

```bash
python -m unittest test_calculator.py -v
```

## Sample Run

See [sample_run.txt](sample_run.txt) and [screenshots/sample_run.png](screenshots/sample_run.png) for an example terminal session covering invalid input recovery, division by zero, unit conversions, and currency conversion.
