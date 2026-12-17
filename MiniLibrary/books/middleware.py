import time
class RequestTimingMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start = time.perf_counter()
        response = self.get_response(request)
        end = time.perf_counter()
        duration_ms = (end - start) * 1000
        print(f"Request Method: {request.method}, Path: {request.path}, Duration: {duration_ms:.2f} ms")
        return response