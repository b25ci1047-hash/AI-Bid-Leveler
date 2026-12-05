from pydantic import BaseModel, Field
from typing import Literal

class Evidence(BaseModel):
    document_name: str
    page: int | None = None
    excerpt: str | None = None

class Product(BaseModel):
    description: str
    quantity: float 
    unit: str | None = None
    evidence: list[Evidence] = Field(default_factory=list)

class Requirements(BaseModel):
    name: str
    value: str
    unit: str | None = None
    evidence: list[Evidence] = Field(default_factory=list)

class EvaluationWeight(BaseModel):
    criterion: str
    weight: float
    source: Literal["explicit", "inferred"]
    reason: str | None = None
    evidence: list[Evidence] = Field(default_factory=list)

class Buyer(BaseModel):
    products: list[Product] = Field(min_length = 1)
    requirements: list[Requirements] = Field(min_length = 1)
    evaluation_weights: list[EvaluationWeight] = Field(default_factory=list)

class Product_supplier(BaseModel):
    description: str
    quantity: float | None = None
    unit_quantity: str | None = None
    price: float | None = None 
    price_scale: str | None = None 
    is_per_unit: bool | None = None
    total_price: float | None = None
    total_price_scale: str | None = None
    evidence: list[Evidence] = Field(default_factory=list)

class Supplier_offer(BaseModel):
    name: str
    value: str
    unit: str | None = None
    evidence: list[Evidence] = Field(default_factory=list)

class Supplier_individual(BaseModel):
    products_supplier: list[Product_supplier] = Field(min_length=1)
    offer: list[Supplier_offer] = Field(min_length=0)
    
class Supplier(BaseModel):
    supplier_name: str
    quotation: list[Supplier_individual]

class Validation_result(BaseModel):
    buyer_requirement: str
    supplier_offer: str | None = None
    direction: Literal["lower", "higher", "boolean"] | None = None
    target_number: float | None = None
    target_text: str | None = None
    offer_number: float | None = None
    offer_text: str | None = None
    status: Literal["unknown", "needs_review", "meets", "deviation"] | None = None
    evidence: list[Evidence] = Field(default_factory=list)
    confidence: float | None = Field(default=None, ge=0, le=1)
    human_review_required: bool
    review_reason: str | None = None

class Validation_supplier(BaseModel):
    name: str
    results: list[Validation_result] = Field(min_length=1)

class Criteria(BaseModel):
    name: str
    weight: float 
    value: float | None = None
    direction: Literal["lower", "higher", "boolean"]
    status: Literal ["meets", "deviation", "unknown", "needs_review"]
    source: str | None = None
    confidence: float
    remark: str | None = None

class Given_weigths(BaseModel):
    name: str
    criterion: list[Criteria] = Field(default_factory=list)

class SupplierWeights(BaseModel):
    evaluations: list[Given_weigths]

class FinalEvaluation(BaseModel):
    recommendation: str
    summary: str
    confidence: float
    human_review_required: bool