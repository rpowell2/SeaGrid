async function loadMap() {
    const response = await fetch("http://127.0.0.1:8000/map");
    const data = await response.json();
    const mapDiv = document.getElementById("map");
    mapDiv.innerHTML = "";

    data.map.forEach(row => {
        row.forEach(tile => {
            const tileDiv = document.createElement("div");
            tileDiv.classList.add("tile");

            const base = document.createElement("div");
            const overlay = document.createElement("div");
            base.classList.add("base");
            overlay.classList.add("overlay");

            // Base terrain
            if (tile.includes("land")) base.classList.add(tile);
            else if (tile === "water") base.classList.add("water");
            else base.classList.add("water");

            // Overlays
            if (tile === "ship") overlay.classList.add("ship");
            if (tile === "settlement") overlay.classList.add("settlement");

            tileDiv.appendChild(base);
            tileDiv.appendChild(overlay);
            mapDiv.appendChild(tileDiv);
        });
    });
}

// Automatically load the map when the page opens
loadMap();

// Add button functionality
document.getElementById("addPlayerBtn").addEventListener("click", async () => {
    await fetch("http://127.0.0.1:8000/add_player?player_id=" + Math.floor(Math.random() * 1000));
    await loadMap();
});
