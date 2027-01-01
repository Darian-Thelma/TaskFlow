import time

from prometheus_client import Counter, Gauge, Histogram, make_asgi_app

REQUESTS = Counter(
    "http_requests_total", "HTTP requests", ["method", "route", "status"]
)
LATENCY = Histogram(
    "http_request_duration_seconds",
    "Request latency",
    ["method", "route"],
    buckets=(0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2.5, 5, 10),
)
QUEUE_DEPTH = Gauge("taskflow_queue_depth", "Pending completion messages")

metrics_app = make_asgi_app()


async def metrics_middleware(request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    route_obj = request.scope.get("route")
    route = getattr(route_obj, "path", "unmatched")  # the template, not the raw path
    REQUESTS.labels(request.method, route, response.status_code).inc()
    LATENCY.labels(request.method, route).observe(time.perf_counter() - start)
    return response
