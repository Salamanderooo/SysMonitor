#Sends requests and receives answers
#basically browser without browser  
import httpx2
from app.schemas.request import RequestConfig
import time

#creates asynchronous client outside of the function 
client = httpx2.AsyncClient()

#creates function which is directly using requestconfig
async def send_request(config: RequestConfig):
    #sends request to outside API
    #certain arguemnts are being taken from config model
    #await lets it wait for async operation to end
    start = time.perf_counter()
    response = await client.request(
        method = config.method,
        url= config.url,
        params= config.params,
        headers= config.headers,
        json= config.body,
        timeout= config.timeout
     )
    stop = time.perf_counter()
    elapsed = stop - start
    
    return response, elapsed
    
    