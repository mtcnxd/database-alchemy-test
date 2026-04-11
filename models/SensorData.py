from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
from database import Base
from datetime import datetime
from sqlalchemy.orm import relationship

class SensorData(Base):
    __tablename__ = "sensor_data"

    id = Column(Integer, primary_key=True)
    sensor_id = Column(Integer, ForeignKey("sensors.id"))
    sensor_value = Column(Integer)
    sensor_status = Column(Boolean)
    last_updated = Column(DateTime, default=datetime.now(), onupdate=datetime.now())

    # Foreign keys
    sensor = relationship("Sensor", back_populates="sensor_data")
