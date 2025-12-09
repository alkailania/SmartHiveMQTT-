import time
import paho.mqtt.client as mqtt

BROKER = "test.mosquitto.org"
PORT = 1883
TOPIC = "smarthive/1/sensors"

# This function runs when we connect to the broker
def on_connect(client, userdata, flags, rc):
    print("Connected with result code", rc)
    # Subscribe to the topic once connected
    client.subscribe(TOPIC)

# This runs whenever a message is received on the subscribed topic
def on_message(client, userdata, msg):
    print(f"Received message on {msg.topic}: {msg.payload.decode()}")

client = mqtt.Client(client_id="SmartHiveSubscriber")
client.on_connect = on_connect
client.on_message = on_message

# Connect to public test broker
client.connect(BROKER, PORT, keepalive=60)

print(f"Subscribed to topic: {TOPIC}")
client.loop_forever()
