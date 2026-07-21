const monthlyData = JSON.parse(
    document.getElementById("monthly-data").textContent
);

new Chart(ctx, {
    type: "line",
    data: {
        labels: monthlyData.labels,
        datasets: [{
            label: "Crime Reports",
            data: monthlyData.values
        }]
    }
});