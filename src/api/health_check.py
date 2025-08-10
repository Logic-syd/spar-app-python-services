# src/api/health_check.py
from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
def health_check():
  """
  Checks if the service is up and running.
  """
  return {"status": "ok"}