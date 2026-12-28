# MQTT Broker Configuration

MQTT_BROKER_HOST = "localhost"
MQTT_BROKER_PORT = 1883
MQTT_KEEPALIVE = 60
MQTT_CLIENT_ID = "fastapi-irrigation-backend"

# MQTT Subscription Configuration

MQTT_TOPIC  = "irrigation/#"
MQTT_QOS = 1

# Zone Configuration
CONFIGURED_ZONE_IDS: frozenset[int] = frozenset({1,2})