function renderPorts(portsArray) {
    const tableBody = document.getElementById('ports-table-body');

    tableBody.innerHTML = '';

    portsArray.forEach(port => {
        
        const row = document.createElement('tr');

        if (port.flagged === true) {
            row.classList.add('danger-row');
        }

        const statusText = port.flagged ? 'DANGER' : 'SAFE';

        row.innerHTML = `
            <td>${escapeHtml(port.port)}</td>
            <td>${escapeHtml(port.pid)}</td>
            <td>${escapeHtml(port.process_name)}</td>
            <td><strong>${statusText}</strong></td>
        `;

        tableBody.appendChild(row);
    });
}