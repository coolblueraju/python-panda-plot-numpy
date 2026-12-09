# Load main.py explicitly so pytest can locate this mirrored sibling module.
import importlib.util
from pathlib import Path

module_path = Path(__file__).with_name("main.py")
spec = importlib.util.spec_from_file_location("interview_basics_main", module_path)
main_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main_module)
weather_check = main_module.weather_check


# A test function verifies each temperature branch with assert statements.
def test_weather_check():
    assert weather_check(-5) == "It's freezing outside!"
    assert weather_check(10) == "It's a bit chilly."
    assert weather_check(20) == "The weather is pleasant."
    assert weather_check(30) == "It's hot outside!"
