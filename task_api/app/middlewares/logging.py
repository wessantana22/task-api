from starlette.middleware.base import BaseHTTPMiddleware

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        print(f"[REQUEST] {request.method} [resquest.url]")
        response = await call_next(request)
        print(f"[RESPONSE] [response.status_code]")
        return response