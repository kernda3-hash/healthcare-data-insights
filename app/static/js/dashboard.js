async function loadDashboard() {
    try {
        const [summaryResponse, trendsResponse] = await Promise.all([
            fetch("/api/summary"),
            fetch("/api/trends")
        ]);

        if (!summaryResponse.ok || !trendsResponse.ok) {
            throw new Error("The dashboard data could not be loaded.");
        }

        const summary = await summaryResponse.json();
        const trends = await trendsResponse.json();

        document.getElementById("total-visits").textContent =
            summary.total_visits.toLocaleString();

        document.getElementById("emergency-visits").textContent =
            summary.total_emergency_visits.toLocaleString();

        document.getElementById("average-wait").textContent =
            summary.average_wait_minutes + " min";

        document.getElementById("readmission-rate").textContent =
            summary.average_readmission_rate + "%";

        document.getElementById("satisfaction").textContent =
            summary.average_satisfaction + "/100";

        createVisitsChart(trends);
        createWaitChart(trends);
        createSatisfactionChart(trends);

    } catch (error) {
        console.error("Dashboard error:", error);
        document.querySelector(".status").textContent = "Unable to load data";
    }
}


function createVisitsChart(data) {
    new Chart(document.getElementById("visitsChart"), {
        type: "line",
        data: {
            labels: data.months,
            datasets: [
                {
                    label: "Total visits",
                    data: data.total_visits,
                    borderColor: "#355c9a",
                    backgroundColor: "rgba(53, 92, 154, 0.12)",
                    fill: true,
                    tension: 0.35
                },
                {
                    label: "Emergency visits",
                    data: data.emergency_visits,
                    borderColor: "#d58a55",
                    backgroundColor: "rgba(213, 138, 85, 0.10)",
                    fill: false,
                    tension: 0.35
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: "bottom"
                }
            }
        }
    });
}


function createWaitChart(data) {
    new Chart(document.getElementById("waitChart"), {
        type: "bar",
        data: {
            labels: data.months,
            datasets: [{
                label: "Wait time (minutes)",
                data: data.average_wait_minutes,
                backgroundColor: "#6e91bd",
                borderRadius: 5
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}


function createSatisfactionChart(data) {
    new Chart(document.getElementById("satisfactionChart"), {
        type: "line",
        data: {
            labels: data.months,
            datasets: [{
                label: "Satisfaction score",
                data: data.satisfaction_score,
                borderColor: "#4a987c",
                backgroundColor: "rgba(74, 152, 124, 0.13)",
                fill: true,
                tension: 0.35
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    min: 0,
                    max: 100
                }
            }
        }
    });
}


document.addEventListener("DOMContentLoaded", loadDashboard);
