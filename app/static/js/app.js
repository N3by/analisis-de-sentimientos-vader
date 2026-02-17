const textInput = document.getElementById("textInput");
const analyzeTextBtn = document.getElementById("analyzeTextBtn");
const textResult = document.getElementById("textResult");

const excelInput = document.getElementById("excelInput");
const processExcelBtn = document.getElementById("processExcelBtn");
const downloadLink = document.getElementById("downloadLink");
const excelStatus = document.getElementById("excelStatus");

analyzeTextBtn.addEventListener("click", async () => {
  textResult.textContent = "Analyzing...";

  const payload = {
    text: textInput.value,
  };

  try {
    const response = await fetch("/api/sentiment/text", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    const body = await response.json();

    if (!response.ok) {
      textResult.textContent = `Error: ${body.detail || "Unknown error"}`;
      return;
    }

    textResult.textContent = JSON.stringify(body, null, 2);
  } catch (error) {
    textResult.textContent = "Error: Could not connect to the server.";
  }
});

processExcelBtn.addEventListener("click", async () => {
  downloadLink.classList.add("hidden");
  excelStatus.textContent = "Processing...";

  const file = excelInput.files[0];
  if (!file) {
    excelStatus.textContent = "Please select a .xlsx file.";
    return;
  }

  const formData = new FormData();
  formData.append("file", file);

  try {
    const response = await fetch("/api/sentiment/excel", {
      method: "POST",
      body: formData,
    });

    if (!response.ok) {
      let detail = "Unknown error";
      try {
        const body = await response.json();
        detail = body.detail || detail;
      } catch (_) {
        // Keep default message if response is not JSON.
      }
      excelStatus.textContent = `Error: ${detail}`;
      return;
    }

    const blob = await response.blob();
    const objectUrl = URL.createObjectURL(blob);
    const disposition = response.headers.get("content-disposition") || "";
    const fileNameMatch = disposition.match(/filename=\"?([^\";]+)\"?/i);
    const fileName = fileNameMatch ? fileNameMatch[1] : "processed.xlsx";

    downloadLink.href = objectUrl;
    downloadLink.download = fileName;
    downloadLink.textContent = `Download ${fileName}`;
    downloadLink.classList.remove("hidden");

    excelStatus.textContent = "File processed successfully.";
  } catch (error) {
    excelStatus.textContent = "Error: Could not connect to the server.";
  }
});
