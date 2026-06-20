import psutil as p
from app.collectors.base import BaseCollector
from datetime import datetime, UTC

class HealthCollector(BaseCollector):
    name = "health"

    def collect(self) -> dict:
        return {
            "cpu_percent" : p.cpu_percent(),
            "memory_percent" : p.virtual_memory().percent ,
            "disk_percent" : p.disk_usage('/').percent,
            "load_avg" : p.getloadavg()[0],
            "timestamp" : datetime.now(UTC).isoformat()
        }

