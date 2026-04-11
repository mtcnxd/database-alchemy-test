from database import SessionLocal
from models.User import User
from models.SensorData import SensorData
from services.SensorService import SensorService
import random
import json
import time

with SessionLocal() as session:
    sensorService = SensorService(session)
    users = session.query(User).filter(User.is_active == True).all()

    for user in users:
        if user.sensors:
            sensor_by_user = json.loads(user.sensors)

            count = 1
            for sensor in sensor_by_user['sensors']:
                result = sensorService.get_sensor_info(sensor_id=sensor)
                last_value = result.sensor_data[-1].sensor_value

                print (f"{count}) User: {user.name} | Sensor: {result.name} | Location: {result.location} | Last Value: {last_value}")

                sensor_data = SensorData (
                    sensor_id=sensor,
                    sensor_value=random.randint(1, 100),
                    sensor_status=True
                )

                sensorService.save_sensor_data(sensor_data)
                count = count + 1
                time.sleep(0.1)
