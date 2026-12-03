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
        Compare every buyer product against the supplier's quoted 
        products as well as every buyer requirement against the 
        supplier's offers. Do not skip products or requirements. 
        Determine the comparison direction: 'lower' if there is a 
        maximum acceptable value, 'higher' if there is a minimum
        acceptable value, and 'boolean' when something has to be present
        or fulfilled. If the direction is defined, the status will be None.
        Extract the buyer's target value and the supplier's offered value.
        Do not invent or modify any value. If supplier has not provided 
        any information, mark the status as 'unknown'. If the requirement 
        or supplier offer is ambiguous, contradictory, or cannot be 
        reliably interpreted, set status to 'needs_review'. Include the 
        supplier's name in the response. Provide evidence for each 
        comparison. Always include the source document's name and page 
        number when available. Include the exact relevant excerpt from 
        the document. Do not fabricate page numbers or excerpts. If no 
        consistent supporting evidence is available, return an empty 
        evidence list. Provide a confidence score between 0 and 1, 
        reflecting how reliably the information and evidence support
        interpretation. Do not assign high confidence to ambiguous
        or unsupported information. Set human_review_required to True 
        whenever the status is 'unknown' or 'needs_review'. Otherwise, 
        set it to False. Provide a review_reason explaining why human 
        intervention is necessary. If no review is required, set it to None.
        Buyer data: {buyer.model_dump_json()}, 
        Supplier data: {supplier.model_dump_json()}
        """,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Validation_supplier,
        )
    )
    return Validation_supplier.model_validate_json(response.text)