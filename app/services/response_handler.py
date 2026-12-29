#Handles responses and parse them
from app.schemas.response import ResponseConfig



def view_response(response,elapsed):
    method = response.method
    status_code = response.status_code
    headers = response.headers
    body = response.json()
    url = response.url
    elapsed_time = elapsed

    response_config = ResponseConfig(
        method = method,
        status_code = status_code,
        headers = headers,
        body = body,
        url = url,
        elapsed_time = elapsed_time
    )
    return response_config



#needs more thinking 
#needs to create and return response_config 