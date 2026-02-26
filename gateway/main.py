from fastapi import FastAPI

app = FastAPI()
interference_router = APIRouter()

@app.get("/")
def read_root():
    return {"Hello": "World"}


@interference_router.get("/inference")
def read_users():
    return [{"name": "Rick"}, {"name": "Morty"}]

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

app.include_router(interference_router)
