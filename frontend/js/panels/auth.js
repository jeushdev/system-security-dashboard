function renderAuth(authArray) {
    const tableBody = document.getElementById('auth-table-body');
    
    tableBody.innerHTML = '';
    if (authArray.length === 0) {
        tableBody.innerHTML = `
            <tr>
                <td colspan="2" style="text-align: center; color: #10b981;">
                    <strong>No recent failed logins (System Secure)</strong>
                </td>
            </tr>
        `;
        return;
    }
    authArray.forEach(log => {
        const row = document.createElement('tr');
        row.classList.add('danger-row');

        row.innerHTML = `
            <td><strong>${escapeHtml(log.time)}</strong></td>
            <td>${escapeHtml(log.message)}</td>
        `;

        tableBody.appendChild(row);
    });
}