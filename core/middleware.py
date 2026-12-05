import time
from django.utils.deprecation import MiddlewareMixin


class RequestLoggingMiddleware(MiddlewareMixin):
    def process_request(self, request):
        self.start_time = time.time()

    def process_response(self, request, response):
        duration = time.time() - self.start_time
        print(f"[{request.method}] {request.path} - {duration:4f}s")
        response['X-Response-Time'] = f"{duration:4f}s"

        return response