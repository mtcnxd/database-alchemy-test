from sqlalchemy import Column, Integer, String, DateTime
from database import Base
from datetime import datetime

class Sensor(Base):
    __tablename__ = "sensors"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    location = Column(Integer)
    updated_at = Column(DateTime, default=datetime.now(), onupdate=datetime.now())
    created_at = Column(DateTime, default=datetime.now())
