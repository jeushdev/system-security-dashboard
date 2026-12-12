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
            <td>${escapeHtml(conn.local_address)}</td>
            <td>${escapeHtml(conn.remote_address)}</td>
            <td><strong>${escapeHtml(conn.process_name)}</strong> (${escapeHtml(conn.pid)})</td>
            <td><strong>${statusText}</strong></td>
        `;

        tableBody.appendChild(row);
    });
}