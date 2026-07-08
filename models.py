from db import Base
from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

class Calculation(Base):
    __tablename__ = "calculations"

    id = Column(Integer, primary_key=True, index=True)

    uuid = Column(String, index=True)

    fuel = Column(String)

    v = Column(Float)

    start_temp = Column(Float)

    end_temp = Column(Float)

    delta_volume = Column(Float)

    final_volume = Column(Float)

    created_at = Column(DateTime, default=datetime.utcnow)