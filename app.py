import yaml
with open('config.yaml') as f:
    config = yaml.safe_load(f)
from fastapi import FastAPI
app = FastAPI()

# Fake "database" - list of products
products = [
    {"id": 1, "name": "Shirt", "price": 20},
    {"id": 2, "name": "Pants", "price": 30}
]

# Get all products (JSON response)
@app.get("/products")
def get_products():
    return products  # Returns JSON like [{"id":1,"name":"Shirt","price":20}]

# Add to cart (simple message)
@app.post("/cart")
def add_to_cart(product_id: int):
    return {"message": f"Added product {product_id} to cart"}  # JSON response