import time
import logging

logger = logging.getLogger(__name__)
class RequestTimingMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.perf_counter()
        response = self.get_response(request)
        end = time.perf_counter()
        duration_ms = (end - start) * 1000
        logger.info("%s %s %s %.2fms", request.method, request.path, duration_ms)
        return response