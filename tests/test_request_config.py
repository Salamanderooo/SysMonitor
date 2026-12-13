from app.schemas.request import RequestConfig

config = RequestConfig(
    method="GET",
    url="https://jsonplaceholder.typicode.com/users"
)

print(config)

configfail = RequestConfig(
    method="PATCH",
    url="https://example.com"
)

print(configfail)


configfail2 = RequestConfig(
    method = "GET",
    url = "nie-jest-url", #rejected 
    timeout = 0 #rejected
)

print(configfail2)