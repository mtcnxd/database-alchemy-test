from models.Sensor import Sensor

sensor = session.query(Sensor).all()

for sensor in sensors:
    print(sensor.name)
