import subprocess, json

class AuthCollector:
    def collect(self):
        try:
            ps_script = "Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4625} -MaxEvents 5 -ErrorAction SilentlyContinue | Select-Object TimeCreated, Message | ConvertTo-Json"

            result = subprocess.run(["powershell", "-Command", ps_script], capture_output=True, text=True)

            if not result.stdout.strip():
                print("No failed logins")
                logs = []
            else:
                logs = json.loads(result.stdout)

            if isinstance(logs, dict): logs = [logs]

            clean_logs = []
            for log in logs:
                clean_logs.append({
                    "time": str(log.get("TimeCreated", "Unknown")),
                    "message": str(log.get("Message", "No details available."))
                })
            return {"auth_attempts": clean_logs}
        except Exception as e:
            return {"auth_attempts": []}