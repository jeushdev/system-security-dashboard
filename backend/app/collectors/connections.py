import psutil 

class ConnectionsCollector:
    def collect(self):
        connections_list = []
        malicious_ports = [4444, 1337, 6666, 31337, 4445]

        connection = psutil.net_connections()

        for conn in connection:
            if conn.status == "ESTABLISHED":
                local_ip = conn.laddr.ip
                local_port = conn.laddr.port
                if conn.raddr:
                    remote_ip = conn.raddr.ip
                    remote_port = conn.raddr.port
                else:
                    remote_ip = ""
                    remote_port = ""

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
                if remote_port in malicious_ports:
                    is_flagged = True
                else:
                    is_flagged = False
                
                current_conn = {
                    "local_address": f"{local_ip}:{local_port}",
                    "remote_address": f"{remote_ip}:{remote_port}" if remote_ip else "None",
                    "pid": pid,
                    "process_name": process,
                    "flagged": is_flagged
                }

                connections_list.append(current_conn)

        return {"connections": connections_list}