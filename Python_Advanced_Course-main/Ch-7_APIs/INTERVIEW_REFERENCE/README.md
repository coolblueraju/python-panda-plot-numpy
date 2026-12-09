# Chapter 7 — APIs Interview Reference

## Annotated Python copy
- `1_apis.py` — inline comments for GET, POST, query parameters, headers, and authentication

## Requests concepts
- `requests.get(url)` sends a GET request.
- `requests.post(url, json=data)` sends a JSON request body.
- `requests.post(url, data=form_data)` sends form-encoded data.
- `response.status_code` contains HTTP status such as 200 or 201.
- `response.json()` deserializes a JSON response.
- `response.headers` contains response metadata.
- `params={}` builds query parameters in the URL.
- Custom headers can identify clients or send authentication.
- Bearer tokens use `Authorization: Bearer <token>`.
- API keys commonly use a custom header such as `X-API-Key`.
- Basic authentication uses `HTTPBasicAuth(username, password)`.

## Interview answer: GET vs POST
GET retrieves resources and is commonly used with query parameters. POST submits data to create or trigger an operation.

## Run
Open `Ch-7_APIs/1_apis.ipynb` for the original examples. The examples send requests to public JSONPlaceholder endpoints, so internet access is required.
