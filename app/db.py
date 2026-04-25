import os
import uuid
import json
from datetime import datetime
from typing import List
from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class PrimeHistory(Base):
    __tablename__ = "prime_history"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    start = Column(Integer)
    end = Column(Integer)
    primes = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

class DBInterface:
    def __init__(self):
        # Using the provided Render.com Postgres URL
        self.db_url = os.getenv("DATABASE_URL", "postgresql://mypostgresdb:B2NQlRUI8LkMUwbIS6qRtJZffqLxUwcY@dpg-d7mc3kt7vvec738huo1g-a.virginia-postgres.render.com/mypostgresdb_smak")
        self.engine = create_engine(self.db_url, pool_pre_ping=True)
        Base.metadata.create_all(self.engine)
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)

    def save_history(self, start: int, end: int, primes: List[int]):
        session = self.SessionLocal()
        try:
            entry = PrimeHistory(
                start=start,
                end=end,
                primes=json.dumps(primes),
                timestamp=datetime.utcnow()
            )
            session.add(entry)
            session.commit()
        finally:
            session.close()

    def get_history(self) -> List[dict]:
        session = self.SessionLocal()
        try:
            results = session.query(PrimeHistory).order_by(PrimeHistory.timestamp.desc()).limit(10).all()
            return [{
                "id": r.id, "start": r.start, "end": r.end,
                "primes": json.loads(r.primes), "timestamp": r.timestamp.isoformat()
            } for r in results]
        finally:
            session.close()
