from database import SessionLocal
from models.User import User
from models.SensorData import SensorData
from services.SensorService import SensorService
import random
import json
import time

def insert_data(sensor):
    sensor_data = SensorData (
        sensor_id=sensor,
        sensor_value=random.randint(1, 100),
        sensor_status=True
    )

    sensorService.save_sensor_data(sensor_data)
    

with SessionLocal() as session:
    sensorService = SensorService(session)
    users = session.query(User).filter(User.is_active == True).all()

    for user in users:
        if user.sensors:
            sensor_by_user = json.loads(user.sensors)

            count = 1
            for sensor in sensor_by_user['sensors']:
                result = sensorService.get_sensor_info(sensor_id=sensor)

                if result.sensor_data:
                    last_value = result.sensor_data[-1].sensor_value
                else:
                    last_value = 0

                print (f"{count}) User: {user.name} | Location: {result.location} | Sensor: {result.name} | Last Value: {last_value}")
                print ("------------------------------------------------------------------------------------------------------------")

                insert_data(sensor)

                count = count + 1
                time.sleep(0.1)
