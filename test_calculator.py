"""Unit tests for the Interactive Calculator & Unit Converter."""

import unittest

import calculator


class TestCalculatorFunctions(unittest.TestCase):
    def test_arithmetic_operations(self) -> None:
        self.assertEqual(calculator.add(10, 5), 15)
        self.assertEqual(calculator.subtract(-4, 6), -10)
        self.assertEqual(calculator.multiply(2.5, 4), 10.0)
        self.assertEqual(calculator.divide(9, 2), 4.5)

    def test_divide_by_zero_returns_message(self) -> None:
        self.assertEqual(calculator.divide(10, 0), "Cannot divide by zero.")

    def test_unit_conversions(self) -> None:
        self.assertAlmostEqual(calculator.km_to_miles(10), 6.21371, places=5)
        self.assertAlmostEqual(calculator.miles_to_km(6.21371), 10.0, places=4)
        self.assertAlmostEqual(calculator.kg_to_pounds(5), 11.0231, places=4)
        self.assertAlmostEqual(calculator.pounds_to_kg(11.0231), 5.0, places=4)
        self.assertAlmostEqual(calculator.celsius_to_fahrenheit(100), 212.0, places=4)
        self.assertAlmostEqual(calculator.fahrenheit_to_celsius(32), 0.0, places=4)

    def test_currency_conversion(self) -> None:
        self.assertAlmostEqual(calculator.convert_currency(10, "USD", "INR"), 840.0, places=2)
        self.assertAlmostEqual(calculator.convert_currency(840, "INR", "USD"), 10.0, places=2)
        self.assertIsNone(calculator.convert_currency(10, "XYZ", "USD"))

    def test_read_number_retries_on_invalid_and_empty_input(self) -> None:
        inputs = iter(["", "abc", "-12.5"])
        outputs: list[str] = []
        value = calculator.read_number(
            "Num: ",
            input_fn=lambda _: next(inputs),
            output_fn=outputs.append,
        )
        self.assertEqual(value, -12.5)
        self.assertEqual(len(outputs), 2)

    def test_main_loop_handles_multiple_inputs_and_quit(self) -> None:
        # Tests: invalid menu choice, add, divide by zero, km->miles, C->F, currency, quit.
        scripted_inputs = iter([
            "9",          # invalid menu option
            "1", "abc", "12", "8",  # add with invalid number recovery
            "4", "10", "0",         # divide by zero
            "5", "1", "5",          # 5 km to miles
            "5", "3", "25",         # 25 C to F
            "5", "7", "USD", "INR", "10",  # currency conversion
            "6",                    # quit
        ])
        outputs: list[str] = []
        calculator.main(
            input_fn=lambda _: next(scripted_inputs),
            output_fn=outputs.append,
        )
        joined = "\n".join(outputs)
        self.assertIn("Please pick a number from 1 to 6.", joined)
        self.assertIn("Result: 12 + 8 = 20", joined)
        self.assertIn("Result: Cannot divide by zero.", joined)
        self.assertIn("Result: 3.1069 miles", joined)
        self.assertIn("Result: 77 F", joined)
        self.assertIn("Result: 10.00 USD = 840.00 INR", joined)
        self.assertIn("Goodbye!", joined)


if __name__ == "__main__":
    unittest.main()
