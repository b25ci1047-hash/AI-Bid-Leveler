from pydantic import BaseModel, Field

class Product(BaseModel):
    description: str
    quantity: float 
    unit: str | None = None

class Requirements(BaseModel):
    name: str
    value: str
    unit: str | None = None

class Buyer(BaseModel):
    products: list[Product] = Field(min_length = 1)
    requirements: list[Requirements] = Field(min_length = 1)

class Product_supplier(BaseModel):
    description: str
    quantity: float
    unit_quantity: str | None = None
    price: float | None = None 
    price_scale: str | None = None 
    is_per_unit: bool | None = None
    total_price: float | None = None
    total_price_scale: str | None = None

class Supplier_offer(BaseModel):
    name: str
    value: str
    unit: str | None = None

class Supplier_individual(BaseModel):
    products_supplier: list[Product_supplier] = Field(min_length=1)
    offer: list[Supplier_offer] = Field(min_length=0)
    
class Supplier(BaseModel):
    supplier_name: str
    quotation: list[Supplier_individual]
    
