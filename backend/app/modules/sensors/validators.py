import math 

from app.modules.sensors.constants import (
    SOIL_MOISTURE_MIN,
    SOIL_MOISTURE_MAX,
    TEMPERATURE_MIN,
    TEMPERATURE_MAX,
    HUMIDITY_MIN,
    HUMIDITY_MAX
)
from app.modules.sensors.schemas import SensorType, SensorUnit 

def validate_soil_moisture(payload: str) -> int:
    try:
        value = int(payload)
    except ValueError:
        raise ValueError(
            "Soil moisture must be an integer"
        ) from None

    if not SOIL_MOISTURE_MIN <= value <= SOIL_MOISTURE_MAX:
        raise ValueError(
            f"Soil moisture must be between "
            f"{SOIL_MOISTURE_MIN} ADC and {SOIL_MOISTURE_MAX} ADC"
        )

    return value

def validate_temperature(payload: str) -> float: 
    try:
        value = float(payload)
    except ValueError:
        raise ValueError(
            "Temperature must be numeric"
        ) from None 

    if not math.isfinite(value):
        raise ValueError(
            "Temperature must be a finite number"
        )

    if not TEMPERATURE_MIN <= value <= TEMPERATURE_MAX:
        raise ValueError(
            f"Temperature must be between "
            f"{TEMPERATURE_MIN}°C and {TEMPERATURE_MAX}°C"
        )

    return value

def validate_humidity(payload: str) -> float:
    try:
        value = float(payload)
    except ValueError:
        raise ValueError(
            "Humidity must be numeric"
        ) from None 

    if not math.isfinite(value):
        raise ValueError(
            "Humidity must be a finite number"
        )

    if not HUMIDITY_MIN <= value <= HUMIDITY_MAX:
        raise ValueError(
            f"Humidity must be between "
            f"{HUMIDITY_MIN}% and {HUMIDITY_MAX}%"
        )

    return value

def validate_sensor_payload(
        sensor_type: SensorType,
        payload: str 
) -> tuple[int | float, SensorUnit]:

    payload = payload.strip()

    if not payload:
        raise ValueError("Sensor payload cannot be empty")

    match sensor_type:
        case SensorType.SOIL_MOISTURE:
            return validate_soil_moisture(payload), SensorUnit.ADC

        case SensorType.TEMPERATURE:
            return validate_temperature(payload), SensorUnit.CELSIUS

        case SensorType.HUMIDITY:
            return validate_humidity(payload), SensorUnit.PERCENT

        case _:
            raise ValueError(f"Unsupported sensor type: {sensor_type}")