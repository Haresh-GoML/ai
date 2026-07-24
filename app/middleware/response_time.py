import time
from fastapi import Request


async def response_time_middleware(
    request: Request,
    call_next,
):
    # Start timer
    start_time = time.perf_counter()

    # Process request
    response = await call_next(request)

    # Stop timer
    process_time = (time.perf_counter() - start_time) * 1000

    # Add response time header
    response.headers["X-Response-Time"] = f"{process_time:.2f} ms"

    return response