from app.core.config import (
    MQTT_TOPIC,
    MQTT_QOS
)

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        print("[MQTT] Connected to broker successfully")

        result, mid = client.subscribe(
            MQTT_TOPIC,
            qos=MQTT_QOS
        )

        if result == 0:
            print(f"[MQTT] Subscription requested: {MQTT_TOPIC}")
        else:
            print(f"[MQTT] Subscription request failed: {result}")
    else:
        print(f"[MQTT] Connection failed: {reason_code}")

def on_subscribe(client, userdata, mid, reason_code_list, properties):
    for reason_code in reason_code_list:
        if reason_code.is_failure:
            print(f"[MQTT] Subscription rejected: {reason_code}")
        else:
            print(f"[MQTT] Subscription confirmed: {reason_code}")

def on_disconnect(client, userdata, disconnect_flags, reason_code, properties):
    if reason_code == 0:
        print("[MQTT] Disconnected from broker")
    else:
        print(f"[MQTT] Unexpected disconnection: {reason_code}")

def on_message(client, userdata, message):
    topic = message.topic
    payload = message.payload.decode("utf-8", errors="replace")

    print(f"[MQTT] Topic: {topic}")
    print(f"[MQTT] Payload: {payload}")