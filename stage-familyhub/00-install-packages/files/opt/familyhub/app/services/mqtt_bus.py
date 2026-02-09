import os
import time
import paho.mqtt.client as mqtt
from db import log, q, dbexec

MQTT_HOST = os.environ.get("MQTT_HOST", "127.0.0.1")
MQTT_PORT = int(os.environ.get("MQTT_PORT", "1883"))

def on_connect(client, userdata, flags, rc):
    log("smarthome", f"MQTT connected rc={rc}")
    rows = q("SELECT id, topic_state FROM devices WHERE topic_state IS NOT NULL AND topic_state <> ''")
    for r in rows:
        client.subscribe(r["topic_state"])

def on_message(client, userdata, msg):
    topic = msg.topic
    payload = msg.payload.decode("utf-8", errors="ignore")
    rows = q("SELECT id FROM devices WHERE topic_state=?", (topic,))
    for r in rows:
        dbexec("UPDATE devices SET last_state=? WHERE id=?", (payload, r["id"]))
    log("smarthome", f"MQTT state: {topic} -> {payload}")

def run_forever():
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    while True:
        try:
            client.connect(MQTT_HOST, MQTT_PORT, 60)
            client.loop_forever()
        except Exception as e:
            log("smarthome", f"MQTT loop error: {e}", level="warn")
            time.sleep(3)
