import streamlit as stl
from pathlib import Path
from core.extraction import extract_document
from core.structuring import structure_buyer, structure_supplier, compare_bids
from core.validation import validate

buyer_structured = None
supplier_list = []

stl.header("Buyer Requirements")
buyer = stl.file_uploader(
    "Upload buyer requirement document",
    type=["pdf", "docx", "xlsx"],
    key="buyer"
)

stl.header("Supplier Quotations")
supplier = stl.file_uploader(
    "Upload supplier quotations",
    type=["pdf", "docx", "xlsx"],
    accept_multiple_files=True,
    key="suppliers"
)

if buyer:
    stl.success(f"Buyer file uploaded: {buyer.name}")
    doc = Path("files/buyer")
    doc.mkdir(parents=True, exist_ok=True)
    file_path=doc/buyer.name
    file_path.write_bytes(buyer.getvalue())
    buyer_data = extract_document(str(file_path))
    buyer_structured= structure_buyer(buyer_data["text"])

if supplier:
    for file in supplier:
        stl.success(f"Supplier file uploaded: {file.name}")
        doc = Path("files/supplier")
        doc.mkdir(parents=True, exist_ok=True)
        file_path =doc/file.name
        file_path.write_bytes(file.getvalue())
        supplier_data = extract_document(str(file_path))
        supplier_structured = structure_supplier(supplier_data["text"])
        supplier_list.append(supplier_structured)

if (buyer_structured and len(supplier_list) > 0 ):
    validation_list = []
    for data in supplier_list:
        validation = compare_bids(buyer_structured, data)
        final_validation = validate(validation)
        validation_list.append(final_validation)
    stl.json([item.model_dump() for item in validation_list])