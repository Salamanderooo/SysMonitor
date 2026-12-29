# SysMonitor

SysMonitor is an early-stage Python project for exploring how to send and monitor HTTP requests to APIs.

## Current status

- A FastAPI application is set up with a `/requests/` route.
- `RequestConfig` describes and validates request settings, including the HTTP method, URL, parameters, headers, body, and timeout (Main request to the set point).
- 'ResponseConfig' describes and validated response settings
- "requests" currently sends direct request to http_client 
- created schems for response_handler 
- in dev response 

## Project structure

- `app/main.py` creates the FastAPI application.
- `app/api/routes/requests.py` defines the current demo route.
- `app/schemas/request.py` defines the `RequestConfig` model.
- `app/services/http_client.py` contains the in-progress HTTP client.
- `tests/` is intended for automated tests.

## Planned work

- Add automated tests for valid and invalid request configurations.
- finish the connection between requests.py with http_client.py and response_handler.py
- add individual tests for certain functions
- check for error handling: timeout, no connection, incorrect answer