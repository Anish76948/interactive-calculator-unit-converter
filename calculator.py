"""Interactive Calculator, Unit Converter, and Currency Converter CLI."""

from typing import Callable, Optional

# Store all linear unit conversion factors in one place for easy updates.
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "miles_to_km": 1.0 / 0.621371,
    "kg_to_pounds": 2.20462,
    "pounds_to_kg": 1.0 / 2.20462,
}

# Reference exchange rates relative to 1 USD (offline static lookup table).
CURRENCY_RATES_PER_USD = {
    "USD": 1.0,
    "INR": 84.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "JPY": 152.0,
}


# Read a valid floating-point number from standard input using a validation loop.
def read_number(
    prompt: str,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> float:
    while True:
        raw = input_fn(prompt).strip()
        if not raw:
            output_fn("Input cannot be empty. Please enter a number, for example 12 or 3.5.")
            continue
        try:
            return float(raw)
        except ValueError:
            output_fn("Please enter a valid number, for example 12, -4, or 3.5.")


# Add two numbers and return the sum.
def add(a: float, b: float) -> float:
    return a + b


# Subtract the second number from the first and return the difference.
def subtract(a: float, b: float) -> float:
    return a - b


# Multiply two numbers and return the product.
def multiply(a: float, b: float) -> float:
    return a * b


# Divide two numbers safely, returning a clear message instead of crashing on zero.
def divide(a: float, b: float) -> float | str:
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Convert kilometers to miles.
def km_to_miles(km: float) -> float:
    return km * CONVERSION_FACTORS["km_to_miles"]


# Convert miles to kilometers.
def miles_to_km(miles: float) -> float:
    return miles * CONVERSION_FACTORS["miles_to_km"]


# Convert kilograms to pounds.
def kg_to_pounds(kg: float) -> float:
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


# Convert pounds to kilograms.
def pounds_to_kg(pounds: float) -> float:
    return pounds * CONVERSION_FACTORS["pounds_to_kg"]


# Convert temperature from Celsius to Fahrenheit.
def celsius_to_fahrenheit(celsius: float) -> float:
    return celsius * 9.0 / 5.0 + 32.0


# Convert temperature from Fahrenheit to Celsius.
def fahrenheit_to_celsius(fahrenheit: float) -> float:
    return (fahrenheit - 32.0) * 5.0 / 9.0


# Convert an amount between supported currencies via USD as the base currency.
def convert_currency(amount: float, from_code: str, to_code: str) -> Optional[float]:
    src = from_code.strip().upper()
    dst = to_code.strip().upper()
    if src not in CURRENCY_RATES_PER_USD or dst not in CURRENCY_RATES_PER_USD:
        return None
    usd_amount = amount / CURRENCY_RATES_PER_USD[src]
    return usd_amount * CURRENCY_RATES_PER_USD[dst]


# Format numbers cleanly without trailing zeroes when unnecessary.
def format_value(value: float | str) -> str:
    if isinstance(value, str):
        return value
    if value == int(value):
        return str(int(value))
    return f"{value:.4f}".rstrip("0").rstrip(".")


# Prompt the user for a supported currency code.
def read_currency_code(
    prompt: str,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> str:
    supported = ", ".join(CURRENCY_RATES_PER_USD.keys())
    while True:
        code = input_fn(prompt).strip().upper()
        if code in CURRENCY_RATES_PER_USD:
            return code
        output_fn(f"Unsupported currency '{code}'. Choose one of: {supported}.")


# Handle the unit and currency conversion submenu.
def run_conversion_menu(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    unit_actions = {
        "1": ("Kilometers", "miles", km_to_miles),
        "2": ("Miles", "km", miles_to_km),
        "3": ("Celsius", "F", celsius_to_fahrenheit),
        "4": ("Fahrenheit", "C", fahrenheit_to_celsius),
        "5": ("Kilograms", "lbs", kg_to_pounds),
        "6": ("Pounds", "kg", pounds_to_kg),
    }

    while True:
        output_fn("\n--- Unit & Currency Conversions ---")
        output_fn("1) Kilometers -> Miles")
        output_fn("2) Miles -> Kilometers")
        output_fn("3) Celsius -> Fahrenheit")
        output_fn("4) Fahrenheit -> Celsius")
        output_fn("5) Kilograms -> Pounds")
        output_fn("6) Pounds -> Kilograms")
        output_fn("7) Currency (USD, INR, EUR, GBP, JPY)")
        output_fn("8) Back to main menu")

        sub_choice = input_fn("Choose a conversion (1-8): ").strip()
        if sub_choice == "8":
            return
        if sub_choice in unit_actions:
            label, unit, converter = unit_actions[sub_choice]
            value = read_number(f"Enter {label}: ", input_fn=input_fn, output_fn=output_fn)
            result = converter(value)
            output_fn(f"Result: {format_value(result)} {unit}")
            return
        if sub_choice == "7":
            supported = ", ".join(CURRENCY_RATES_PER_USD.keys())
            output_fn(f"Supported currencies (reference rates): {supported}")
            from_code = read_currency_code("From currency: ", input_fn=input_fn, output_fn=output_fn)
            to_code = read_currency_code("To currency: ", input_fn=input_fn, output_fn=output_fn)
            amount = read_number(f"Amount in {from_code}: ", input_fn=input_fn, output_fn=output_fn)
            while amount < 0:
                output_fn("Currency amount cannot be negative.")
                amount = read_number(f"Amount in {from_code} (>= 0): ", input_fn=input_fn, output_fn=output_fn)
            converted = convert_currency(amount, from_code, to_code)
            if converted is not None:
                output_fn(f"Result: {amount:.2f} {from_code} = {converted:.2f} {to_code}")
            return
        output_fn("Please pick an option from 1 to 8.")


# Run the main interactive calculator menu loop until the user selects Quit.
def main(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    arithmetic_ops = {
        "1": ("+", add),
        "2": ("-", subtract),
        "3": ("*", multiply),
        "4": ("/", divide),
    }

    output_fn("=== Interactive Calculator & Unit Converter ===")
    while True:
        output_fn("\n1) Add  2) Subtract  3) Multiply  4) Divide  5) Convert units/currency  6) Quit")
        choice = input_fn("Choose an option (1-6): ").strip()

        if choice == "6":
            output_fn("Goodbye!")
            break
        if choice in arithmetic_ops:
            symbol, operation = arithmetic_ops[choice]
            first = read_number("First number: ", input_fn=input_fn, output_fn=output_fn)
            second = read_number("Second number: ", input_fn=input_fn, output_fn=output_fn)
            result = operation(first, second)
            if isinstance(result, str):
                output_fn(f"Result: {result}")
            else:
                output_fn(
                    f"Result: {format_value(first)} {symbol} {format_value(second)} = {format_value(result)}"
                )
        elif choice == "5":
            run_conversion_menu(input_fn=input_fn, output_fn=output_fn)
        else:
            output_fn("Please pick a number from 1 to 6.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
