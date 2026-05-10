from fastapi import FastAPI

app = FastAPI()

# In-memory "database" — just a Python list for now
items = []

# just testing cache


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/items")
def get_items():
    return {"items": items}


@app.post("/items")
def add_item(name: str):
    items.append(name)
    return {"message": f"Item '{name}' added", "total": len(items)}


@app.delete("/items/{name}")
def delete_item(name: str):
    if name in items:
        items.remove(name)
        return {"message": f"Item '{name}' removed"}
    return {"error": "Item not found"}