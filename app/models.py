from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class PrimeResponse(BaseModel):
    start: int
    end: int
    primes: List[int]
    count: int
    timestamp: datetime

class HistoryEntry(BaseModel):
    id: Optional[str] = None
    start: int
    end: int
    primes: List[int]
    timestamp: datetime
