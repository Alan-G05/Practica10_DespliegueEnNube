import pickle
from fastapi import FastAPI

app = FastAPI(title="Recomendaciones")

with open("./top5.pkl", "rb") as file:
    sim_g = pickle.load(file)

@app.get("/")
def status():
    return {"status": "ok"}

@app.get("/recommends/{song_index}")
def obtener_recomendaciones(song_index: int, top_n: int = 5):
    return {
        "indices_recomendados": sim_g[song_index].tolist()
    }