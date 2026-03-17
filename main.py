from database import SessionLocal
from models.Sensor import Sensor
from models.User import User
from services.APIService import APIService

# start new database session
session = SessionLocal()

# Search all rows in sensors table
sensors = session.query(Sensor).all()
for sensor in sensors:
    print(sensor.location, sensor.created_at)

# Search a row by id
test = session.get(Sensor, 274)
print(test.location)

# Create a new row in users table
new_user = User(
    name="John Deere",
    email="address@domain.com",
    phone="+52.9999454545",
    is_active=True
)

session.add(new_user)
session.commit()

session.close()

apiService = APIService()

date_time = apiService.getDateTime()

print(f"Current date {date_time['date']} and time {date_time['time']} on the server")