from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Response, status
import traceback


class RequestHandler(BaseHTTPMiddleware):

    async def dispatch(self, request, call_next):
        try:
            response = await call_next(request)
            # print(await response.body())
            # status_code = (
            #     status.HTTP_200_OK
            #     if response["status"] == True
            #     else status.HTTP_400_BAD_REQUEST
            # )
            return response
        except Exception as e:
            traceback.print_exc()
            return Response(content=f"Exception : {e}", status_code=500)
