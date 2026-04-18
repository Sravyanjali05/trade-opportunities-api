from fastapi import HTTPException

requests_count = {}

def rate_limit(user):
    if user not in requests_count:
        requests_count[user] = 1
    else:
        requests_count[user] += 1

    if requests_count[user] > 5:
        raise HTTPException(status_code=429, detail="Too many requests")