import time


class RequestTimeMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        start_time = time.time()

        response = self.get_response(request)

        end_time = time.time()

        print(
            f"[{request.method}] {request.path} "
            f"выполнен за {end_time - start_time:.3f} сек."
        )

        return response