from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop"},
    {"id": 2, "name": "Mobile"},
    {"id": 3, "name": "Keyboard"}
]

@app.get("/")
def home():
    return {"message": "Sample Store API"}

@app.get("/products")
def get_products():
    return products