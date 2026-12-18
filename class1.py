from fastapi import FastAPI
app = FastAPI()


Work_order = {
    "work_order_id": 1,
    "work_order_name": "Fix the sink",
    "work_order_description": "The sink is leaking and needs to be fixed.",
}


@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/work-order")
async def read_work_order():
    return Work_order

# uv run python -m fastapi dev class1.py