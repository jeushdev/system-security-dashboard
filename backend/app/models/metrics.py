from pydantic import BaseModel
from datetime import datetime
from typing import Any

class HealthMetric(BaseModel):
    cpu_percent: float
    memory_percent: float
    disk_percent: float
    load_avg: float = []
    timestamp: datetime

class PortEntry(BaseModel):
    port: int
    pid:  Any
    process_name: str
    flagged: bool