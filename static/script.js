const btn = document.getElementById("btn");
const resultEl = document.getElementById("result");
const debugEl = document.getElementById("debug");

btn.addEventListener("click", async () => {
  const text = document.getElementById("inputText").value.trim();
  const direction = document.getElementById("direction").value;
  resultEl.textContent = "⏳ Menerjemahkan...";
  debugEl.textContent = "";

  if (!text) {
    resultEl.textContent = "⚠️ Masukkan teks terlebih dahulu.";
    return;
  }

  try {
    const res = await fetch("/translate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text, direction })
    });
    const data = await res.json();
    if (!res.ok) {
      resultEl.textContent = data.error || "⚠️ Gagal menerjemahkan.";
      debugEl.textContent = JSON.stringify(data, null, 2);
      return;
    }
    resultEl.textContent = data.translation;
    debugEl.textContent = JSON.stringify({ model: data.model }, null, 2);
  } catch (e) {
    resultEl.textContent = "⚠️ Error jaringan.";
    debugEl.textContent = String(e);
  }
});
