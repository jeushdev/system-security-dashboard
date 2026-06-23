import psutil 

class PortsCollector:
    def collect(self):
        ports_list = []
        dangerous_ports = [21, 23, 445, 3389, 5900]

        connection = psutil.net_connections()

        for conn in connection:
            if conn.status == "LISTEN":
                port = conn.laddr.port
                if conn.pid is not None:
                    pid = conn.pid
                    try:
                        process = psutil.Process(pid).name()
                    except psutil.NoSuchProcess:
                        process = "Process Died"
                    except psutil.AccessDenied:
                        process = "Access Denied"
                else:
                    pid = "Unknown"
                    process = "Unknown"
                if port in dangerous_ports:
                    is_flagged = True
                else:
                    is_flagged = False
                
                current_port = {"port": port, "pid": pid, "process_name": process, "flagged": is_flagged}
                ports_list.append(current_port)
        
        return {"ports": ports_list} 