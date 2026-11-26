import os
import secrets
from pathlib import Path

from dotenv import load_dotenv
from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader

load_dotenv(Path(__file__).with_name(".env"))

EXPECTED_KEY = os.environ["CLINIC_API_KEY"]

if not EXPECTED_KEY:
    raise RuntimeError("CLINIC_API_KEY cannot be empty.")

key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

def verify_api_key(key: str | None = Depends(key_header)):
    if not key or not secrets.compare_digest(key, EXPECTED_KEY):
        raise HTTPException(status_code=403, detail="Invalid API key")