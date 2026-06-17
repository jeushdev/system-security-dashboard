from pydantic import BaseModel
from datetime import datetime

class HealthMetric(BaseModel):
    cpu_percent: float
    memory_percent: float
    disk_percent: float
    load_avg: float = []
    timestamp: datetime


