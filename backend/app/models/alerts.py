from enum import Enum
from pydantic import BaseModel, Field
from datetime import datetime
import uuid

class Severity(Enum):
    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"

class AlertEvent(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    severity: Severity
    message: str
    timestamp : datetime = Field(default_factory=datetime.now)
    source : str