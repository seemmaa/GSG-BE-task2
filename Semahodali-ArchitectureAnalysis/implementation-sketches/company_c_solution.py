import asyncio
from httpx import AsyncClient  # supports http/2

class ConnectionManager:
    def __init__(self, service_urls, max_connections=100):
        # multiplex many requests over few connections
        # use httpx AsyncClient with http2=True and limits
        self.clients = {
            svc: AsyncClient(http2=True, limits=Limits(max_connections=max_connections))
            for svc in service_urls
        }

    async def fanout(self, calls):
        # calls:  list of (service_name, path, json)
        tasks = [self.clients[s].post(path, json=payload, timeout=0.8) for s, path, payload in calls]
        # run concurrently using HTTP/2 streams over few TCP connections
        results = await asyncio.gather(*tasks, return_exceptions=True)
        return results
 

