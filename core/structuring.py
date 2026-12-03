from dotenv import load_dotenv
from google import genai
from google.genai import types
from core.classes import Buyer, Supplier, Validation_supplier

load_dotenv()
client = genai.Client()

def structure_buyer(text):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"""
        Extract the buyer's products and requirements
        from the following document.
        Only extract information explicitly present.
        Do not invent or assume missing information.
        Document:
        {text}
        """,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Buyer
        )
    )
    return Buyer.model_validate_json(response.text)

def structure_supplier(text):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"""
        Extract the supplier's quoted products and offers
        from the following document.
        Only extract information explicitly present.
        Do not invent or assume missing information.
        Do not treat missing prices or terms as zero.
        Document:
        {text}
        """,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Supplier
        )
    )
    return Supplier.model_validate_json(response.text)

def compare_bids(buyer: Buyer, supplier: Supplier):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"""
        Compare the supplier's quotation against the buyer's
        requirements. Mark a comparison as "meets" if the 
        supplier satisfies the buyer's requirement.Mark it 
        as "deviation" if the supplier explicitly fails to 
        satisfy the requirement. Mark it as "unknown" if the 
        necessary information is missing. Mark it as 
        "needs_review" if the information is ambiguous or 
        cannot be reliably compared. Do not invent, assume, 
        or modify any values. Do not treat missing information 
        as compliance.
        Buyer data: {buyer.model_dump_json()}, 
        Supplier data: {supplier.model_dump_json()}
        """,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Validation_supplier,
        )
    )
    return Validation_supplier.model_validate_json(response.text)