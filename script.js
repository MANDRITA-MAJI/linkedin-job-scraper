async function startScraping() {
    const title = document.getElementById('jobTitle').value;
    const location = document.getElementById('jobLocation').value;
    const loadingMsg = document.getElementById('loadingMsg');
    const tableBody = document.getElementById('resultsBody');

    // Show loading message and clear old results
    loadingMsg.style.display = "block";
    tableBody.innerHTML = "";

    try {
        // Send the data to your Python backend running on port 5000
        const response = await fetch("http://127.0.0.1:5000/scrape", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ title: title, location: location })
        });

        const jobs = await response.json();

        // Loop through the data Python sent back and create HTML rows
        jobs.forEach(job => {
            const row = `<tr>
                <td>${job.job_title || "N/A"}</td>
                <td>${job.company_name || "N/A"}</td>
                <td>${job.time_posted || "N/A"}</td>
                <td>${job.num_applicants || "N/A"}</td>
            </tr>`;
            tableBody.innerHTML += row;
        });
    } catch (error) {
        alert("Error connecting to Python. Is your backend running?");
    } finally {
        // Hide the loading message
        loadingMsg.style.display = "none";
    }
}