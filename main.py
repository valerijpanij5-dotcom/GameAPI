from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI()
@app.delete("/player/{id}")




def delete_player(id: int):
    cursor.execute("DELETE FROM players WHERE id = ?", (id,))
    conn.commit()
    row = cursor.fetchone()
    if row is not None:
        return {'error': 'Player not found'}
    conn.commit()
    return {'error': 'Player not found'}




conn = sqlite3.connect("game.db", check_same_thread=False)
cursor = conn.cursor()






