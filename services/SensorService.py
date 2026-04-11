from database import SessionLocal
from models.SensorData import SensorData
from models.Sensor import Sensor

class SensorService:
    def __init__(self, session):
        self.session = session

    def get_sensor_info(self, sensor_id):
        return self.session.query(Sensor)\
            .filter(Sensor.id == sensor_id)\
            .first()

    def get_sensor_data(self, sensor_id):
        return self.session.query(SensorData)\
            .filter(SensorData.sensor_id == sensor_id)\
            .order_by(SensorData.last_updated.desc())\
            .first()

    def save_sensor_data(self, sensor_data):
        try: 
            self.session.add(sensor_data)
            self.session.commit()
            return True

        except Exception as e:
            self.session.rollback()
            print(f"AN ERROR OCURRED WHEN SAVING DATA: {e}")
            return False
    
    def update_sensor_data(self):
        pass

    def delete_sensor_data(self):
        pass
