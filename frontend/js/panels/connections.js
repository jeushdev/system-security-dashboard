function renderConnections(connectionsArray) {
    const tableBody = document.getElementById('connections-table-body');

    tableBody.innerHTML = '';

    connectionsArray.forEach(conn => {
        const row = document.createElement('tr');
        if (conn.flagged === true) {
            row.classList.add('danger-row');
        }

        const statusText = conn.flagged ? 'SUSPICIOUS' : 'OK';

        row.innerHTML = `
            <td>${conn.local_address}</td>
            <td>${conn.remote_address}</td>
            <td><strong>${conn.process_name}</strong> (${conn.pid})</td>
            <td><strong>${statusText}</strong></td>
        `;

        tableBody.appendChild(row);
    });
}