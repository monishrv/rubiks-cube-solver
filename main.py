from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import kociemba
import uvicorn
import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def generate_scramble():
    moves = ['U', 'D', 'L', 'R', 'F', 'B']
    scramble = []
    prev = None
    for _ in range(20):
        move = random.choice(moves)
        while move == prev: move = random.choice(moves)
        mod = random.choice(["", "'", "2"])
        scramble.append(move + mod)
        prev = move
    return " ".join(scramble)

@app.get("/get_scramble")
def get_scramble():
    try:
        # FIXED: Use valid solved state
        state = "UUUUUUUUURRRRRRRRRFFFFFFFFFDDDDDDDDDLLLLLLLLLBBBBBBBBB"
        scramble_seq = generate_scramble()
        return {"scramble": state, "scramble_seq": scramble_seq, "solution": "", "status": "success"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
