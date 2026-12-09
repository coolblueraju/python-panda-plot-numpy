import pytest

# Load main.py explicitly to keep this reference suite self-contained.
import importlib.util
from pathlib import Path

module_path = Path(__file__).with_name("main.py")
spec = importlib.util.spec_from_file_location("interview_errors_main", module_path)
main_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main_module)
weather = main_module.weather


def test_weather_check():
    w = weather()
    assert w.weather_check(-5) == "It's freezing outside!"
    assert w.weather_check(10) == "It's a bit chilly."
    assert w.weather_check(20) == "The weather is pleasant."
    assert w.weather_check(30) == "It's hot outside!"


def test_rain_check():
    w = weather()
    assert w.rain_check(0.8) == "It's likely to rain. Don't forget your umbrella!"
    assert w.rain_check(0.5) == "There's a chance of rain. You might want to carry an umbrella."
    assert w.rain_check(0.2) == "It's unlikely to rain today."


def test_divide():
    w = weather()
    assert w.divide(10, 2) == 5
    assert w.divide(9, 3) == 3

    # pytest.raises verifies that exactly this exception and message occur.
    with pytest.raises(ValueError, match="Cannot divide by zero!"):
        w.divide(10, 0)
