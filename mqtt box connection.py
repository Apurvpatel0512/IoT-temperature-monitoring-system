import paho.mqtt.client as mqtt
import pymongo
import time
import json

# MQTT Broker Configuration
MQTT_BROKER = "127.0.0.1"  # Replace with your MQTT broker address
MQTT_PORT = 1883  # Default MQTT port
MQTT_TOPIC = "test/topic"  # Replace with your desired topic

# MongoDB Configuration
MONGO_URI = "mongodb://localhost:27017/"  # Replace with your MongoDB connection string
DATABASE_NAME = "DemoDB"  # Replace with your database name
COLLECTION_NAME = "admin"  # Replace with your collection name

# Initialize MQTT Client
mqtt_client = mqtt.Client()

# Callback function for when the client connects to the broker
def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("Connected to MQTT Broker")
    else:
        print(f"Failed to connect, return code {rc}")

mqtt_client.on_connect = on_connect

def on_message(client, userdata, msg):
    try:
        received_data = json.loads(msg.payload.decode())  # Decode JSON message
        print(f"Received from MQTT: {received_data}")
        
 # Store in MongoDB
        try:
            collection.insert_one(received_data)
            print(f"Stored in MongoDB: {received_data}")
        except Exception as e:
            print(f"Error storing in MongoDB: {e}")

        # Process and potentially publish back to MQTT
        processed_data = process_data(received_data) # Example processing function
        if processed_data: # Check if there is any processed data to publish
            publish_to_mqtt(processed_data)



    except json.JSONDecodeError:
        print("Received invalid JSON from MQTT")
    except Exception as e:
        print(f"Error processing MQTT message: {e}")


mqtt_client.on_connect = on_connect
mqtt_client.on_message = on_message  # Set the message callback
mqtt_client.connect(MQTT_BROKER, MQTT_PORT)
mqtt_client.loop_start()

# Initialize MongoDB Client
try:
    mongo_client = pymongo.MongoClient(MONGO_URI)
    db = mongo_client[DATABASE_NAME]
    collection = db[COLLECTION_NAME]
    print("Connected to MongoDB")
except pymongo.errors.ConnectionFailure as e:
    print(f"Failed to connect to MongoDB: {e}")
    exit()  # Exit the script if MongoDB connection fails


def publish_to_mqtt(data):
    try:
        mqtt_client.publish(MQTT_TOPIC, json.dumps(data)) # Publish data as JSON
        print("Data published to MQTT")
    except Exception as e:
        print(f"Error publishing to MQTT: {e}")

def insert_into_mongodb(data):
    try:
        collection.insert_one(data)
        print("Data inserted into MongoDB")
    except Exception as e:
        print(f"Error inserting into MongoDB: {e}")


def process_data(data):
    return data

# Example usage:
if __name__ == "__main__":
    mqtt_client.connect(MQTT_BROKER, MQTT_PORT)
    mqtt_client.loop_start()  

    try:
        if True:
            sample_data = {"sensor_id": "123", "temperature": 25, "humidity": 60}

            processed_data = process_data(sample_data) # Process the Data

            publish_to_mqtt(processed_data)
            insert_into_mongodb(processed_data)

            # Simulate a delay (adjust as needed)
            # time.sleep(5)  # Publish and insert every 5 seconds (remove if you don't need a loop)

    except KeyboardInterrupt:
        print("Exiting...")
    finally:
        mqtt_client.loop_stop()  # Stop the MQTT loop
        mqtt_client.disconnect()
        mongo_client.close() # Close MongoDB connection
