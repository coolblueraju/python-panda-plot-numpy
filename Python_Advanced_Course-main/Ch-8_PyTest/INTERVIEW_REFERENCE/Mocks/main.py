# requests is an external dependency, so tests replace it with a mock.
import requests


def api_call(url):
    # Calling this normally performs a real network request.
    response = requests.get(url)
    # Extract JSON into the application-specific response shape.
    return {"data": response.json()}
