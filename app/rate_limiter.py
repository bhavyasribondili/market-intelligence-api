# app/utils/rate_limiter.py
import time
from fastapi import HTTPException

# In-memory store: {username: [(timestamp1), (timestamp2), ...]}
user_requests = {}

# Maximum requests per window
MAX_REQUESTS = 5
WINDOW_SECONDS = 60  # 1 minute

def rate_limit(user: str):
    now = time.time()
    requests = user_requests.get(user, [])

    # Remove expired requests
    requests = [req_time for req_time in requests if now - req_time < WINDOW_SECONDS]

    if len(requests) >= MAX_REQUESTS:
        raise HTTPException(
            status_code=429,
            detail=f"Rate limit exceeded: {MAX_REQUESTS} requests per {WINDOW_SECONDS} seconds."
        )

    # Add current request timestamp
    requests.append(now)
    user_requests[user] = requests