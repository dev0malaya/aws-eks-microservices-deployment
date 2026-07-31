import os
import datetime
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Product Catalog Service", version="1.0.0")

class Product(BaseModel):
    id: str
    name: str
    description: str
    price: float
    category: str
    in_stock: bool

PRODUCTS_DB = [
    Product(id="prod-101", name="AWS EKS Managed Node", description="Elastic Kubernetes node instance", price=199.99, category="Compute", in_stock=True),
    Product(id="prod-102", name="Managed PostgreSQL RDS", description="High availability database", price=149.50, category="Database", in_stock=True),
    Product(id="prod-103", name="Redis Cache Cluster", description="In-memory cache cluster", price=79.00, category="Cache", in_stock=True)
]

@app.get("/health")
def health():
    return {
        "status": "UP",
        "service": "product-service",
        "timestamp": datetime.datetime.utcnow().isoformat()
    }

@app.get("/api/v1/products", response_model=List[Product])
def get_products(category: Optional[str] = None):
    if category:
        return [p for p in PRODUCTS_DB if p.category.lower() == category.lower()]
    return PRODUCTS_DB

@app.get("/api/v1/products/{product_id}", response_model=Product)
def get_product_by_id(product_id: str):
    for p in PRODUCTS_DB:
        if p.id == product_id:
            return p
    raise HTTPException(status_code=404, detail="Product not found")

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 5002))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)
