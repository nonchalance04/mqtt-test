from threading import Lock
from app.core.types import ZoneId

from app.modules.sensors.schemas import SensorReading, SensorType

type SensorKey = tuple[ZoneId | None, SensorType]

class SensorStorage:
    def __init__(self) -> None:
        self._readings: dict[SensorKey, SensorReading] = {}
        self._lock = Lock()

    def save(self, reading: SensorReading) -> None:
        key: SensorKey = (
            reading.zone_id,
            reading.sensor_type
        )

        with self._lock:
            self._readings[key] = reading

    def get(self, zone_id: ZoneId | None, sensor_type: SensorType) -> SensorReading | None:
        key: SensorKey = (zone_id, sensor_type)

        with self._lock:
            return self._readings.get(key)

    def get_all(self) -> list[SensorReading]:
        with self._lock:
            return list(self._readings.values())

sensor_storage = SensorStorage()