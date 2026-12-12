function connectWebSocket() {
    console.log("Attempting to connect to WebSocket...");
    
    const ws = new WebSocket('ws://localhost:8000/ws');

    // If DASHBOARD_TOKEN is set, open the page as /#your-token
    ws.onopen = function() {
        const token = decodeURIComponent(location.hash.slice(1));
        if (token) {
            ws.send(token);
        }
    };

    ws.onmessage = function(event) {
        const data = JSON.parse(event.data);

        const cpuCard = document.getElementById('cpu-card');
        if (cpuCard) {
            cpuCard.innerText = `CPU: ${data.cpu_percent}%`;
        }
        if (typeof updateChart === "function") {
            updateChart(data.cpu_percent, data.timestamp);
        }
        if (data.ports) {
            renderPorts(data.ports);
        }
        if (data.processes) {
            renderProcesses(data.processes);
        }
        if (data.connections) {
            renderConnections(data.connections);
        }
        if (data.auth_attempts) {
            renderAuth(data.auth_attempts);
        }
        if (data.alerts) {
            handleAlerts(data.alerts);
        }
    };

    ws.onclose = function(event) {
        console.warn("WebSocket disconnected. Reconnecting in 3 seconds...");

        const cpuCard = document.getElementById('cpu-card');
        if (cpuCard) {
            cpuCard.innerText = 'CPU: Disconnected...';
        }
        setTimeout(connectWebSocket, 3000);
    };

    ws.onerror = function(error) {
        console.error("WebSocket encountered an error: ", error);
    };
}

connectWebSocket();