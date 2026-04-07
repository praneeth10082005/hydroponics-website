function fetchSensorData() {
    fetch('/api/sensor')
    .then(response => response.json())
    .then(data => {
        document.getElementById('temp').innerText = data.temperature;
        document.getElementById('humidity').innerText = data.humidity;
        document.getElementById('pH').innerText = data.pH;
        document.getElementById('tds').innerText = data.TDS;
        document.getElementById('water_level').innerText = data.water_level;
    });
}

function checkNutrients() {
    const payload = {
        crop: document.getElementById('cropName').value,
        growth_stage: document.getElementById('growthStage').value,
        pH: parseFloat(document.getElementById('inputPH').value || 0),
        TDS: parseFloat(document.getElementById('inputTDS').value || 0)
    };

    fetch('/api/nutrients', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(payload)
    })
    .then(res => res.json())
    .then(data => {
        const output = document.getElementById('advice-output');
        output.innerHTML = `<strong>Status:</strong> ${data.pH}<br><strong>Action:</strong> ${data.nutrient}`;
        output.style.display = "block"; // Make sure it's visible
    });
}

function predictGrowth() {
    const payload = {
        environment_data: {
            temperature: parseFloat(document.getElementById('predTemp').value || 0),
            humidity: parseFloat(document.getElementById('predHum').value || 0),
            pH: parseFloat(document.getElementById('inputPH').value || 6.0),
            TDS: parseFloat(document.getElementById('inputTDS').value || 1200)
        }
    };

    fetch('/api/growth', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(payload)
    })
    .then(res => res.json())
    .then(data => {
        const output = document.getElementById('growth-output');
        output.innerHTML = `<strong>Result:</strong> ${data.prediction}<br><strong>Score:</strong> ${data.growth_score}/4`;
        output.style.display = "block";
    });
}

function controlMotor(motor, action) {
    fetch('/api/motor', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({motor, action})
    })
    .then(res => res.json())
    .then(data => alert(data.status));
}

setInterval(fetchSensorData, 5000);
window.onload = fetchSensorData;