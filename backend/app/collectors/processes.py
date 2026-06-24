import psutil

class ProcessesCollector:
    def collect(self):
        process_list = []
        safe_processes = ["System Idle Process", "System", "svchost.exe", "csrss.exe", "services.exe", "lsass.exe", "winlogon.exe", "smss.exe", "spoolsv.exe"]

        for proc in psutil.process_iter(['pid', 'name', 'username', 'cpu_percent', 'memory_percent']):
            try:
                p_info = proc.info
                if p_info['username'] == "NT AUTHORITY\\SYSTEM" and p_info['name'] not in safe_processes:
                    is_flagged = True
                else:
                    is_flagged = False
                
                current_process = {
                    "pid": p_info['pid'],
                    "name": p_info['name'] or "Unknown",
                    "username": p_info['username'] or "Unknown",
                    "cpu_percent": p_info['cpu_percent'] or 0.0,
                    "memory_percent": p_info['memory_percent'] or 0.0,
                    "flagged": is_flagged
                }

                process_list.append(current_process)

            except psutil.NoSuchProcess:
                continue
            except psutil.AccessDenied:
                continue
        
        process_list.sort(key=lambda x: x['cpu_percent'], reverse=True)

        return {"processes": process_list[:20]}