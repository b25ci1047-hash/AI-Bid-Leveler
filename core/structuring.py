from dotenv import load_dotenv
from google import genai
from google.genai import types
from core.classes import Buyer
from core.classes import Supplier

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