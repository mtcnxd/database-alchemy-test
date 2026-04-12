from database import SessionLocal
from models.User import User
from models.SensorData import SensorData
from services.SensorService import SensorService
import random
import json
import time

def get_userid_data(userid):
    with SessionLocal() as session:
        sensorService = SensorService(session)
        user = session.query(User).filter(User.id == userid).first()

        if not user:
            print(f"The userid with key {userid} not found")
            return

        if user.sensors:
            sensor_by_user = json.loads(user.sensors)

            count = 1
            for sensor in sensor_by_user['sensors']:
                result = sensorService.get_sensor_info(sensor_id=sensor)

                if result.sensor_data:
                    last_value = result.sensor_data[-1].sensor_value
                else:
                    last_value = 0

                print (f"{count}) User: {user.name} | Sensor: {result.name} | Location: {result.location} | Last Value: {last_value}")
                print ("------------------------------------------------------------------------------------------------------------")
                count = count + 1
                time.sleep(0.1)


while True:
    userid = input("Enter a userid value: ")
    print (f"Reading data for userid: {userid}")
    get_userid_data(userid)