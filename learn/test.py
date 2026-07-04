


from fastapi import FastAPI
app = FastAPI()



players = [
    {"name": "John", "coins": 200},
    {"name": "Alex", "coins": 500},
    {"name": "Max", "coins": 50}
]

item = {
    'name': 'Sword',
    'price': 150
}



@app.post("/buy/{name}")
def buy_item(name: str):
    player = next((player for player in players if player["name"] == name), None)
    if not player:
        return {"error": "Player not found"}

    if player["coins"] < item["price"]:
        return {"error": "Not enough coins"}

    player["coins"] -= item["price"]
    return {"message": f"{player['name']} bought {item['name']} for {item['price']} coins", "remaining_coins": player["coins"]}
