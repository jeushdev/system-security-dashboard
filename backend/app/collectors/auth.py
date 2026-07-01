import subprocess, json, platform

class AuthCollector:
    def collect(self):
        current_os = platform.system()

        if current_os == "Windows":
            return self._get_windows_auth_stats()
        if current_os == "Linux":
            return self._get_linux_auth_stats()
        
        return {"auth_attempts": []}
        

    def _get_windows_auth_stats(self):
        try:
            ps_script = "Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4625} -MaxEvents 5 -ErrorAction SilentlyContinue | Select-Object TimeCreated, Message | ConvertTo-Json"

            result = subprocess.run(["powershell", "-Command", ps_script], capture_output=True, text=True)

            if not result.stdout.strip():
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
        
    def _get_linux_auth_stats(self):
        try:
            log_file = "/var/log/auth.log"
            with open(log_file,'r' ) as f:
                lines = f.readlines()[-50:]
            
            clean_logs = []
            for line in lines:
                if "failed password" in line or "authentication" in line.lower():
                    clean_logs.append({
                        "time": line[:15],
                        "message": line[16:].strip()
                    })
            
            return {"auth_attempts": clean_logs[-5:]}
            

                

           

        except Exception as e:
            return {"auth_attempts": []}