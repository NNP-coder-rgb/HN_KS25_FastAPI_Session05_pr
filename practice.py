from fastapi import FastAPI, HTTPException
from typing import Optional
from pydantic import BaseModel, Field

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=3)
    price: float = Field(gt = 0)

@app.post("/products", status_code=201)
def create_product(product: ProductCreate):
    new_id = max((pro["id"] for pro in products), default = 0) + 1
    if product.name.strip() == "":
        raise HTTPException(
            status_code=422,
            detail="Ten khong duoc de trong"
        )
    
    new_pro = {
        "id": new_id,
        "name": product.name,
        "price": product.price
    }

    products.append(new_pro)
    return {
        "status": "success",
        "message": "Tao san pham thanh cong",
        "data": new_pro
    }


@app.get("/products")
def read_students():
    return {
        "status": "success",
        "message": "Lay danh sach sinh vien thanh cong",
        "data": products
    }

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    product = next((pro for pro in products if pro["id"] == product_id), None)
    if product:
        products.remove(product)
        return {
            "message": "Xoa thanh cong",
            "data": product
        }
    else:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )