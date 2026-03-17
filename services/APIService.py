import httpx

class APIService():
    def __init__(self):
        self.baseUrl = "https://mecanicarubio.com/api"

    def getDateTime(self):
        url = f"{self.baseUrl}/sensors/time"
        response = httpx.get(url)
        return response.json()
    
