# Load main.py explicitly so the mocked requests module belongs to this implementation.
import importlib.util
from pathlib import Path

module_path = Path(__file__).with_name("main.py")
spec = importlib.util.spec_from_file_location("interview_mock_main", module_path)
main_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main_module)
api_call = main_module.api_call


# mocker fixture replaces external dependencies so no real network call occurs.
def test_api_call(mocker):
    # Patch requests.get on the dynamically loaded implementation module.
    mock_get = mocker.patch.object(main_module.requests, "get")

    # Configure response.json() to return a nested dictionary.
    mock_get.return_value.json.return_value = {"main": {"key": "value"}}

    result = api_call("https://api.openweathermap.org/data/2.5/weather?q=London&appid=123")

    # Assert the application transforms the mock response correctly.
    assert result == {"data": {"main": {"key": "value"}}}
