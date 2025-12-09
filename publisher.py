import time
import random
import json
import paho.mqtt.client as mqtt

BROKER = "test.mosquitto.org"
PORT = 1883
TOPIC = "smarthive/1/sensors"

client = mqtt.Client(client_id="SmartHivePublisher")
client.connect(BROKER, PORT, keepalive=60)

print(f"Publishing fake hive data to topic: {TOPIC}")
try:
    while True:
        # Fake sensor values
        temperature = round(random.uniform(30.0, 40.0), 2)   # degrees C
        humidity = round(random.uniform(40.0, 80.0), 2)      # percent
        sound_level = round(random.uniform(10.0, 50.0), 2)   # fake dB

        payload = {
            "hiveId": 1,
            "temperature": temperature,
            "humidity": humidity,
            "sound": sound_level,
            "timestamp": time.time()
        }

        message = json.dumps(payload)
        result = client.publish(TOPIC, message)
        status = result[0]

        if status == 0:
            print(f"Sent: {message}")
        else:
            print("Failed to send message")

        time.sleep(5)  # wait 5 seconds between messages
except KeyboardInterrupt:
    print("Stopping publisher...")
    client.disconnect()
