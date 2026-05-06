import firestore
import time

# Initialize Firestore
db = firestore.Firestore(
    project='myapplication-012',        # Your Firebase Project ID
    api_key='AIzaSyCh_xx-NFUL5L7_mLdfBTAK8jih8wSl68c',       # From Firebase project settings
    email='Ap_database@gmail.com',   # Firebase Auth email
    password='temperature_humidity'          # Firebase Auth password
)

# Reference to your collection (e.g. "SensorReadings")
collection = db.collection("SensorReadings")

# Simulated sensor readings (replace with real sensor values)
temperature = 28.5
humidity = 72

# Current timestamp (UTC in ISO format)
timestamp = time.gmtime()
iso_time = "{}-{:02d}-{:02d}T{:02d}:{:02d}:{:02d}Z".format(
    timestamp[0], timestamp[1], timestamp[2], timestamp[3], timestamp[4], timestamp[5]
)

# Data payload to store in Firestore
data = {
    'temperature': temperature,
    'humidity': humidity,
    'timestamp': iso_time
}

# Add document to Firestore
doc = collection.add(data)

print("Data sent to Firestore:", doc)