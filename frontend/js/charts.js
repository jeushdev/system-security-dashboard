// js/charts.js

const ctx = document.getElementById('cpuChart').getContext('2d');

const cpuChart = new Chart(ctx, {
    type: 'line',
    data: {
        labels: [], // Timestamps
        datasets: [{
            label: 'CPU Usage (%)',
            data: [], // CPU percentages
            borderColor: 'rgb(75, 192, 192)',
            tension: 0.3, // Adds a slight curve to the line
            pointRadius: 2  // Makes the dots smaller
        }]
    },
    options: {
        animation: false, // Crucial for live data so it doesn't lag
        scales: {
            y: {
                min: 0,
                max: 100 // Locks the Y-axis from 0 to 100%
            }
        }
    }
});

// This function is globally available so main.js can call it
function updateChart(value, timestamp) {
    // Convert "2026-06-20T10:30:02" to "10:30:02 AM"
    const timeString = new Date(timestamp).toLocaleTimeString();

    // Push new data
    cpuChart.data.labels.push(timeString);
    cpuChart.data.datasets[0].data.push(value);

    // Enforce the 60-point limit (Slide the graph left)
    if (cpuChart.data.labels.length > 60) {
        cpuChart.data.labels.shift();
        cpuChart.data.datasets[0].data.shift();
    }

    // Render the new frame
    cpuChart.update();
}