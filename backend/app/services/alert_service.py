from collections import deque
from datetime import datetime, timedelta
from app.models.alerts import AlertEvent, Severity

class AlertService:
    def __init__(self):
        self.history = deque(maxlen=50)
        self.previous_ports = set()
        self.recent_auth_failures = []
    
    def check(self, payload: dict) -> list[AlertEvent]:
        new_alerts = []
        cpu = payload.get("cpu_percent", 0.0)
        memory = payload.get("memory_percent", 0.0)

        if cpu > 90.0:
            new_alerts.append(AlertEvent(
                severity=Severity.CRITICAL, 
                message=f"CPU utilization spiked to {cpu}%", 
                source="health"
            ))
        if memory > 85.0:
            new_alerts.append(AlertEvent(
                severity=Severity.WARNING, 
                message=f"Memory utilization spiked to {memory}%", 
                source="health"
            ))

        processes = payload.get("processes", [])

        for proc in processes:
            if proc.get("is_flagged") == True:
                new_alerts.append(AlertEvent(
                    severity=Severity.WARNING,
                    message=f"{proc} is flagged.",
                    source="processes"
                ))

        ports_list = payload.get("ports", [])
        current_ports = {p.get("port") for p in ports_list if isinstance(p, dict) and "port" in p}

        newly_opened_ports = current_ports - self.previous_ports

        for port in newly_opened_ports:
            new_alerts.append(AlertEvent(
                severity=Severity.WARNING,
                message=f"New port opened: {port}",
                source="ports"
            ))

        self.previous_ports = current_ports

        failed_count = payload.get("recent_failed_logins", 0)

        if failed_count > 0:
            self.recent_auth_failures.append(datetime.now())
        
        now = datetime.now()
        cutoff_time = now - timedelta(seconds=60)
        self.recent_auth_failures = [timestamp for timestamp in self.recent_auth_failures if timestamp > cutoff_time]

        if len(self.recent_auth_failures) > 5:
            new_alerts.append(AlertEvent(
                severity=Severity.CRITICAL,
                message="Too many authentication failures.",
                source="auth"
            ))
        
        self.history.extend(new_alerts)
        return new_alerts