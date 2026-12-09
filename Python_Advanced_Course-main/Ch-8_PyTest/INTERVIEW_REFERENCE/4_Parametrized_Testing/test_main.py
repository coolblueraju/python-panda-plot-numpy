import importlib.util
from pathlib import Path
import pytest

# Load main.py explicitly for reliable discovery in mirrored folders.
module_path = Path(__file__).with_name("main.py")
spec = importlib.util.spec_from_file_location("interview_param_main", module_path)
main_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main_module)
weather_check = main_module.weather_check


# Each tuple supplies temp and expected; pytest runs one test case per row.
@pytest.mark.parametrize("temp,expected", [
    (-5, "It's freezing outside!"),
    (10, "It's a bit chilly."),
    (20, "The weather is pleasant."),
    (30, "It's hot outside!"),
])
def test_weather_check(temp, expected):
    assert weather_check(temp) == expected
