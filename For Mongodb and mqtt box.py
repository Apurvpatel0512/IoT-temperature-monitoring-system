import paho.mqtt.client as mqtt
import time

# MQTT WebSocket Configuration
BROKER = "localhost"
PORT = 9001  # WebSocket port
TOPIC = "test/websocket"

# Callback when connected
def on_connect(client, userdata, flags, rc):
    print("Connected with result code:", rc)
    client.subscribe(TOPIC)

# Callback when message is received
def on_message(client, userdata, msg):
    print(f"Received message: {msg.payload.decode()} on topic {msg.topic}")

# Create MQTT client with WebSocket support
client = mqtt.Client(transport="websockets")

client.on_connect = on_connect
client.on_message = on_message

# Connect to the broker
client.connect(BROKER, PORT, 60)

# Start loop to process network traffic
client.loop_start()

# Publish messages
for i in range(5):
    message = f"WebSocket MQTT message {i+1}"
    client.publish(TOPIC, message)
    print(f"Published: {message}")
    time.sleep(2)

# Stop loop and disconnect
client.loop_stop()
client.disconnect()