from fastapi import FastAPI, HTTPException

app = FastAPI()

fake_items = {"1": "apple", "2": "banana"}

@app.get("/items/{item_id}")
def read_item(item_id: str):
    if item_id not in fake_items:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id, "name": fake_items[item_id]}

# Example request: GET /items/3
# Example response:
# {
#   "detail": "Item not found"
# }
