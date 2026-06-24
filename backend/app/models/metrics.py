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

class ProcessEntry(BaseModel):
    pid: int
    name: str
    username: str
    cpu_percent: float
    memory_percent: float
    flagged: bool

class ConnectionEntry(BaseModel):
    local_addr: str
    remote_addr: str
    pid: Any
    process_name : str
    flagged: bool

class AuthEntry(BaseModel):
    time: str
    message: str