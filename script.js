function previewImage(event) {
    const file = event.target.files[0];
    if (!file) return;

    const preview = document.getElementById("preview");
    const label = document.getElementById("uploadLabel");
    const btn = document.getElementById("predictBtn");
    const resultCard = document.getElementById("resultCard");
    const errorMsg = document.getElementById("errorMsg");

    preview.src = URL.createObjectURL(file);
    preview.style.display = "block";
    label.style.display = "none";
    btn.disabled = false;

    // Reset previous results
    resultCard.style.display = "none";
    errorMsg.style.display = "none";
}

async function predict() {
    const file = document.getElementById("image").files[0];
    if (!file) return;

    const btn = document.getElementById("predictBtn");
    const resultCard = document.getElementById("resultCard");
    const errorMsg = document.getElementById("errorMsg");

    btn.textContent = "Predicting...";
    btn.disabled = true;
    errorMsg.style.display = "none";
    resultCard.style.display = "none";

    const formData = new FormData();
    formData.append("image", file);

    try {
        const response = await fetch("/predict", { method: "POST", body: formData });
        const data = await response.json();

        if (data.error) {
            errorMsg.textContent = "Error: " + data.error;
            errorMsg.style.display = "block";
        } else {
            // Flask already sends confidence as percentage (round to 2 decimal)
            const confidence = data.confidence;

            document.getElementById("predictionText").textContent = data.prediction;
            document.getElementById("confidenceText").textContent = "Confidence: " + confidence + "%";
            document.getElementById("confidenceBar").style.width = confidence + "%";
            resultCard.style.display = "block";
        }
    } catch (err) {
        errorMsg.textContent = "Failed to connect to server.";
        errorMsg.style.display = "block";
    }

    btn.textContent = "Predict";
    btn.disabled = false;
}