# Load main.py explicitly so the test does not depend on a shared module name.
import importlib.util
from pathlib import Path

module_path = Path(__file__).with_name("main.py")
spec = importlib.util.spec_from_file_location("interview_classes_main", module_path)
main_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main_module)
weather = main_module.weather


# Create a fresh object before testing an instance method.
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
