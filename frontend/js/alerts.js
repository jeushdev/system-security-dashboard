function handleAlerts(newAlerts) {
    if (!newAlerts || newAlerts.length === 0) return;

    const tableBody = document.getElementById('alerts-body');

    newAlerts.forEach(alert => {
        createToast(alert);

       const row = document.createElement('tr');
        
       const time = new Date(alert.timestamp).toLocaleTimeString();
        
        row.innerHTML = `
            <td>${time}</td>
            <td><span class="badge badge-${alert.severity.toLowerCase()}">${alert.severity}</span></td>
            <td>${escapeHtml(alert.source.toUpperCase())}</td>
            <td>${escapeHtml(alert.message)}</td>
        `;
        
       tableBody.insertBefore(row, tableBody.firstChild);

      if (tableBody.children.length > 10) {
            tableBody.removeChild(tableBody.lastChild);
        }
    });
}

function createToast(alert) {
    const container = document.getElementById('toast-container');
    const toast = document.createElement('div');
    
    toast.className = `toast ${alert.severity.toLowerCase()}`;
    toast.innerText = `[${alert.source.toUpperCase()}] ${alert.message}`;
    
    container.appendChild(toast);

    setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transition = 'opacity 0.5s ease';
        setTimeout(() => toast.remove(), 500);
    }, 5000);
}