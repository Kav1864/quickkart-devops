from fastapi import FastAPI

app = FastAPI(title="QuickKart API")

products = [
    {"id": 1, "name": "Apple", "price": 120, "category": "Fruits"},
    {"id": 2, "name": "Banana", "price": 60, "category": "Fruits"},
    {"id": 3, "name": "Milk", "price": 30, "category": "Dairy"},
    {"id": 4, "name": "Bread", "price": 40, "category": "Bakery"},
    {"id": 5, "name": "Tomato", "price": 35, "category": "Vegetables"}
]

@app.get("/")
def home():
    return {"message": "Welcome to QuickKart!"}

@app.get("/products")
def get_products():
    return products
@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {"error": "Product not found"}
@app.get("/categories/{category}")
def get_category(category: str):
    return [
        product for product in products
        if product["category"].lower() == category.lower()
    ]

