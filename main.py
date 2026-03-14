from database import engine, SessionLocal
from models.Sensor import Sensor

session = SessionLocal()

sensors = session.query(Sensor).all()

print("Sensores encontrados:")

for sensor in sensors:
    print(sensor.location, sensor.created_at)

session.close()