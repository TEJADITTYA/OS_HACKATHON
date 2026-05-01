let processes = [];

async function loadProcesses() {
  const res = await fetch("http://127.0.0.1:5000/processes");
  processes = await res.json();

  document.getElementById("processes").innerText =
    JSON.stringify(processes, null, 2);
}

async function runScheduler() {
  const algo = document.getElementById("algo").value;

  const res = await fetch("http://127.0.0.1:5000/schedule", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      algorithm: algo,
      processes: processes
    })
  });

  const data = await res.json();

  document.getElementById("results").innerText =
    JSON.stringify(data, null, 2);
}