document.addEventListener("DOMContentLoaded", function () {

    /* ==========================
       Crime Trend (Demo Data)
       ========================== */

    const trendCtx = document.getElementById("crimeTrendChart");

    if (trendCtx) {

        new Chart(trendCtx, {
            type: "line",
            data: {
                labels: [
                    "Jan",
                    "Feb",
                    "Mar",
                    "Apr",
                    "May",
                    "Jun",
                    "Jul",
                    "Aug",
                    "Sep",
                    "Oct",
                    "Nov",
                    "Dec"
                ],
                datasets: [{
                    label: "Crime Reports",
                    data: [12,18,10,21,25,19,24,29,35,28,26,31],
                    tension: .4,
                    fill: true
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        display: true
                    }
                }
            }
        });

    }

    /* ==========================
       Crime Type
       ========================== */

    const crimeTypeElement = document.getElementById("crime-type-data");

    if (crimeTypeElement) {

        const crimeTypeData = JSON.parse(crimeTypeElement.textContent);

        const labels = crimeTypeData.map(item => item.crime_type);

        const values = crimeTypeData.map(item => item.total);

        new Chart(document.getElementById("crimeTypeChart"), {

            type: "doughnut",

            data: {

                labels: labels,

                datasets: [{

                    data: values

                }]

            }

        });

    }

    /* ==========================
       Status Chart
       ========================== */

    const statusElement = document.getElementById("status-data");

    if (statusElement) {

        const statusData = JSON.parse(statusElement.textContent);

        const labels = statusData.map(item => item.status);

        const values = statusData.map(item => item.total);

        new Chart(document.getElementById("statusChart"), {

            type: "bar",

            data: {

                labels: labels,

                datasets: [{

                    label: "Cases",

                    data: values

                }]

            }

        });

    }

});