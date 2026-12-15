# SysMonitor

SysMonitor is an early-stage Python project for exploring how to send and monitor HTTP requests to APIs.

## Current status

- A FastAPI application is set up with a `/requests/` route.
- `RequestConfig` describes and validates request settings, including the HTTP method, URL, parameters, headers, body, and timeout.
- An asynchronous HTTP client is being developed, but it is not connected to the route yet.
- "requests" currently sends direct request to http_client 

## Project structure

- `app/main.py` creates the FastAPI application.
- `app/api/routes/requests.py` defines the current demo route.
- `app/schemas/request.py` defines the `RequestConfig` model.
- `app/services/http_client.py` contains the in-progress HTTP client.
- `tests/` is intended for automated tests.

## Planned work

- Created Schem for response hanlder
- Implement response_hanlder for the response.py 
- Send a request to the configured URL and return useful response details.
- Add automated tests for valid and invalid request configurations.
- Record request results and response times.