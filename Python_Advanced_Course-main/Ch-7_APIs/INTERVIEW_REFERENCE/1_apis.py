# requests makes HTTP calls and exposes status, headers, URL, and response body.
import requests
import json


# GET: retrieve one post and print its response details.
url = "https://jsonplaceholder.typicode.com/posts/2"
response = requests.get(url)

print(response.status_code)  # HTTP status code
print(response.url)          # Final request URL
print(response.headers)      # Response metadata
print(response.json())       # Parsed JSON dictionary
print(json.dumps(response.json(), indent=2))  # Pretty-print JSON


# POST: send a JSON body.
url = "https://jsonplaceholder.typicode.com/posts"
data = {"title": "foo", "body": "bar", "userId": 1}
response = requests.post(url, json=data)
print(response.status_code)
print(json.dumps(response.json(), indent=2))


# POST: send form-encoded data instead of JSON.
form_data = {"title": "xyz", "body": "abc", "userId": 1}
response = requests.post(url, data=form_data)
print(response.status_code)
print(json.dumps(response.json(), indent=2))


# GET: params become query parameters in the URL.
params = {"userId": 1, "id": 1}
response = requests.get(url, params=params)
print(response.status_code)
print(json.dumps(response.json(), indent=2))


# Custom headers can identify the client or carry an API key.
headers = {"User-Agent": "Python", "Accept": "application/json", "Custom-Header": "CustomValue"}
response = requests.get(url, headers=headers)
print(response.status_code)
print(response.headers)

# Bearer authentication is normally sent through the Authorization header.
auth_headers = {"Authorization": "Bearer YOUR_TOKEN", "Content-Type": "application/json"}

# API-key authentication commonly uses a provider-specific header.
api_headers = {"X-API-Key": "your_api_key_here"}

# Basic authentication can be supplied through HTTPBasicAuth.
from requests.auth import HTTPBasicAuth
response = requests.get(url, auth=HTTPBasicAuth("username", "password"))
