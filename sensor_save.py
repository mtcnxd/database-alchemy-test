from database import SessionLocal
from models.SensorData import SensorData
from services.SensorService import SensorService
import random

with SessionLocal() as session:
    sensorService = SensorService(session)

    sensor_data = SensorData (
        sensor_id=random.randint(1, 10),
        sensor_value=random.randint(1, 100),
        sensor_status=True
    )

    if sensorService.save_sensor_data(sensor_data):
        result = sensorService.get_sensor_data(row_id=1)

        print(f"Data saved successfully: {result.sensor.name} - {result.sensor_value} degrees at {result.last_updated}")

    else:
        print(f"Data not saved")
