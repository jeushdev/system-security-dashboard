from enum import Enum
from pydantic import BaseModel, Field, UUID4
from datetime import datetime

class Severity(Enum):
    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"

class AlertEvent(BaseModel):
    id: UUID4 = Field(default_factory=UUID4)
    severity: Severity
    message: str
    timestamp : datetime = Field(default_factory=datetime.now)
    source : str