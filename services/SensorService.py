from database import SessionLocal
from models.SensorData import SensorData
from models.Sensor import Sensor

class SensorService:
    def __init__(self, session):
        self.session = session

    def get_sensor_data(self, row_id):
        return self.session.query(SensorData)\
            .filter(SensorData.id == row_id)\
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
