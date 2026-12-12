function renderProcesses(processesArray) {
    const tableBody = document.getElementById('processes-table-body');

    tableBody.innerHTML = '';

    processesArray.forEach(proc => {
        const row = document.createElement('tr');
        if (proc.flagged === true) {
            row.classList.add('warning-row');
        }
        const cpuStr = proc.cpu_percent.toFixed(1) + '%';
        const memStr = proc.memory_percent.toFixed(1) + '%';
        row.innerHTML = `
            <td><strong>${escapeHtml(proc.name)}</strong></td>
            <td>${escapeHtml(proc.pid)}</td>
            <td>${escapeHtml(proc.username)}</td>
            <td>${cpuStr}</td>
            <td>${memStr}</td>
        `;

        tableBody.appendChild(row);
    });
}