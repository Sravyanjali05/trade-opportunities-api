from fastapi import HTTPException

API_KEY = "mysecretkey"

def verify_api_key(api_key):
    if api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")