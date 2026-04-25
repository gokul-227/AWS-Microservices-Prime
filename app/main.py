from fastapi import FastAPI, Query, HTTPException
from datetime import datetime
from typing import List
import prime
import models
import db

app = FastAPI(title="Prime Microservice", version="1.0.0")
db_interface = db.DBInterface()

@app.get("/primes", response_model=models.PrimeResponse)
async def get_primes(start: int = Query(..., ge=0), end: int = Query(..., ge=0)):
    if start > end: raise HTTPException(status_code=400, detail="Start <= end")
    primes = prime.generate_primes_in_range(start, end)
    db_interface.save_history(start, end, primes)
    return models.PrimeResponse(start=start, end=end, primes=primes, count=len(primes), timestamp=datetime.utcnow())

@app.get("/history", response_model=List[models.HistoryEntry])
async def get_history():
    return db_interface.get_history()

@app.get("/health")
async def health():
    return {"status": "healthy"}
