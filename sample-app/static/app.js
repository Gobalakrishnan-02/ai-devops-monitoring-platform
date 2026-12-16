
async function loadHealth() {
    try {
        const response = await fetch("/api/health");
        const data = await response.json();

        document.getElementById("health").innerText =
            data.status;

        document.getElementById("app-status").innerText =
            data.status;

    } catch (error) {
        document.getElementById("health").innerText =
            "Unavailable";

        document.getElementById("app-status").innerText =
            "Offline";
    }
}

async function loadMetrics() {
    try {
        const response = await fetch("/api/metrics-summary");
        const data = await response.json();

        document.getElementById("cpu").innerText =
            data.cpu + "%";

        document.getElementById("memory").innerText =
            data.memory + "%";

        document.getElementById("uptime").innerText =
            data.uptime + " sec";

    } catch (error) {
        console.error("Metrics error:", error);
    }
}

async function loadIncidents() {
    try {
        const response = await fetch("/api/incidents");
        const incidents = await response.json();

        const container =
            document.getElementById("incident-list");

        container.innerHTML = "";

        incidents.forEach(incident => {
            const div = document.createElement("div");

            div.className = "incident";

            const description = document.createElement("span");
            description.textContent =
                incident.service + " - " + incident.message;

            const severity = document.createElement("span");
            severity.className = "severity";
            severity.textContent =
                incident.severity + " | " + incident.status;

            div.append(description, severity);
            container.appendChild(div);
        });

    } catch (error) {
        console.error("Incident error:", error);
    }
}

async function simulateError() {
    try {
        await fetch("/api/simulate-error");

    } catch (error) {
        // The endpoint intentionally returns HTTP 500.
    }

    loadIncidents();
    loadMetrics();
}

async function refreshDashboard() {
    await loadHealth();
    await loadMetrics();
    await loadIncidents();
}

refreshDashboard();

setInterval(refreshDashboard, 5000);
