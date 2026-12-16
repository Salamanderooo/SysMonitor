#Handles responses and parse them
from app.schemas.response import ResponseConfig



def view_response(response,elapsed):
    method = response.method
    status_code = response.status_code
    headers = response.headers
    body = response.json()
    url = response.url
    elapsed_time = elapsed


#needs more thinking 
#needs to create and return response_config 