from pydantic import BaseModel

class Product(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool = True


product_one = Product(id=1, name="Laptop", price=999.99, in_stock=True)
print(product_one)

product_two = Product(id=2, name="Mouse", price=24.33)
print(product_two)
# product_three = Product(name="keyboard")

# uv run python .\product_model.py