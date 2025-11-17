from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from game import Game
import uvicorn
import os

app = FastAPI()
game = Game(size=10)

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve frontend files from ../frontend
frontend_path = os.path.join(os.path.dirname(__file__), "../frontend")
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

@app.get("/")
def read_index():
    return FileResponse(os.path.join(frontend_path, "index.html"))

@app.get("/map")
def get_map():
    return {"map": game.map}

@app.post("/move")
def move_player(player_id: int, x: int, y: int):
    success = game.move_player(player_id, x, y)
    return {"success": success}

@app.get("/add_player")
def add_player(player_id: int):
    game.add_player(player_id)
    return {"status": "ok", "player": player_id}



if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
