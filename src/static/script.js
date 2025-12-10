const stage = new NGL.Stage("viewport");
window.addEventListener("resize", () => stage.handleResize());

let proteinComponent = null;

// Lab colors palette (use repeatedly for motifs)
const colors = [
  "#b9c8d2", // blue
  "#f0bec8", // pink
  "#a1c6b8",
  "#f3d9b1",
  "#c7b9e1",
  "#e1c7b9",
];


const activeReps = new Map();

// Auto-upload when user selects a PDB file
document.getElementById("pdbfile").addEventListener("change", async (event) => {
  const fileInput = event.target;
  if (!fileInput.files.length) return alert("Upload a PDB file first.");
  const file = fileInput.files[0];

  // Clear previous viewer
  stage.removeAllComponents();
  activeReps.clear();

  // Load protein
  proteinComponent = await stage.loadFile(file);
  proteinComponent.addRepresentation("cartoon", { color: "white" });
  proteinComponent.autoView();

  // Send to backend
  const form = new FormData();
  form.append("pdb", file);

  let data;
  try {
    const res = await fetch("/upload", { method: "POST", body: form });
    data = await res.json();
  } catch (err) {
    console.error("Backend error:", err);
    return;
  }

  buildCheckboxes(data);
});

/*
function buildCheckboxes(data) {
  const resultsDiv = document.getElementById("results");
  resultsDiv.innerHTML = "";

  Object.entries(data).forEach(([motifName, info], idx) => {
    const positions = info.positions || [];
    if (!positions.length) return;

    const row = document.createElement("div");
    row.className = "motif-row";

    const cb = document.createElement("input");
    cb.type = "checkbox";
    cb.dataset.matches = JSON.stringify(positions);
    cb.dataset.color = colors[idx % colors.length]; // assign lab colors cyclically
    cb.onchange = toggleHighlight;

    const label = document.createElement("label");
    //label.textContent = ` ${motifName} (${info.count} hits)`;
    label.textContent = `${motifName.replace(/_/g, ' ').replace(/\b\w/g, c => c.toUpperCase())} (${info.count} hits)`;

    label.style.marginLeft = "6px";
   

    row.appendChild(cb);
    row.appendChild(label);
    resultsDiv.appendChild(row);
  });
*/
function buildCheckboxes(data) {
  const resultsDiv = document.getElementById("results");
  resultsDiv.innerHTML = "";

  Object.entries(data).forEach(([motifName, info], idx) => {
    const positions = info.positions || [];
    if (!positions.length) return;

    const displayName = motifName.replace(/_/g, " ").replace(/\b\w/g, c => c.toUpperCase());
    const pastelColor = colors[idx % colors.length];

    const card = document.createElement("div");
    card.className = "motif-card";
    card.style.cssText = `
      display: flex; align-items: center; gap: 8px; padding: 12px;
      border: 1px solid ${pastelColor};
      border-radius: 14px;
      background: linear-gradient(135deg, rgba(255,255,255,0.85), ${pastelColor}40);
      cursor: pointer;
      transition: background 0.2s, transform 0.1s;
    `;
    card.onmouseover = () => { 
      card.style.background = `linear-gradient(135deg, rgba(255,255,255,0.9), ${pastelColor}60)`; 
      card.style.transform = "scale(1.03)"; 
    };
    card.onmouseout = () => { 
      card.style.background = `linear-gradient(135deg, rgba(255,255,255,0.85), ${pastelColor}40)`; 
      card.style.transform = "scale(1)"; 
    };

    const cb = document.createElement("input");
    cb.type = "checkbox";
    cb.dataset.matches = JSON.stringify(positions);
    cb.dataset.color = pastelColor;
    cb.onchange = toggleHighlight;

    const textDiv = document.createElement("div");
    textDiv.style.flex = "1";

    const nameDiv = document.createElement("div");
    nameDiv.textContent = displayName;
    nameDiv.style.fontFamily = "monospace";
    nameDiv.style.fontWeight = "600";
    nameDiv.style.color = "#333";

    const hitsDiv = document.createElement("div");
    hitsDiv.textContent = `${info.count} hits`;
    hitsDiv.style.fontSize = "0.85rem";
    hitsDiv.style.color = "#555";

    textDiv.appendChild(nameDiv);
    textDiv.appendChild(hitsDiv);

    card.appendChild(cb);
    card.appendChild(textDiv);

    card.addEventListener("click", (e) => {
      if (e.target !== cb) {
        cb.checked = !cb.checked;
        cb.dispatchEvent(new Event("change"));
      }
    });

    resultsDiv.appendChild(card);
  });

  const clearBtn = document.createElement("button");
  clearBtn.textContent = "Clear Highlights";
  clearBtn.style.marginTop = "10px";
  clearBtn.style.background = "#f0bec8";
  clearBtn.style.color = "#333";
  clearBtn.style.border = "none";
  clearBtn.style.padding = "6px 12px";
  clearBtn.style.borderRadius = "6px";
  clearBtn.style.fontWeight = "bold";
  clearBtn.style.cursor = "pointer";
  clearBtn.onmouseover = () => clearBtn.style.background = "#b9c8d2";
  clearBtn.onmouseout = () => clearBtn.style.background = "#f0bec8";

  clearBtn.onclick = () => {
    if (!proteinComponent) return;
    activeReps.forEach(rep => proteinComponent.removeRepresentation(rep));
    activeReps.clear();
    resultsDiv.querySelectorAll("input[type=checkbox]").forEach(cb => cb.checked = false);
  };

  resultsDiv.appendChild(document.createElement("br"));
  resultsDiv.appendChild(clearBtn);
}


function toggleHighlight(e) {
  if (!proteinComponent) return;

  const cb = e.target;
  const checked = cb.checked;
  const matches = JSON.parse(cb.dataset.matches || "[]");
  const color = cb.dataset.color;

  if (!matches.length) return;

  if (!checked && activeReps.has(cb)) {
    proteinComponent.removeRepresentation(activeReps.get(cb));
    activeReps.delete(cb);
    return;
  }

  if (checked) {
    const sele = matches.map(r => `resi ${r}`).join(" or ");
    const rep = proteinComponent.addRepresentation("spacefill", {
      sele: sele,
      opacity: 0.8,
      color: color
    });
    activeReps.set(cb, rep);
  }
}
