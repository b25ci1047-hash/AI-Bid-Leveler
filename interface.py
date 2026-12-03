import streamlit as stl
from pathlib import Path
from core.extraction import extract_document
from core.structuring import structure_buyer
from core.structuring import structure_supplier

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
    stl.json(buyer_structured.model_dump())

if supplier:
    supplier_list = []
    for file in supplier:
        stl.success(f"Supplier file uploaded: {file.name}")
        doc = Path("files/supplier")
        doc.mkdir(parents=True, exist_ok=True)
        file_path =doc/file.name
        file_path.write_bytes(file.getvalue())
        supplier_data = extract_document(str(file_path))
        supplier_structured = structure_supplier(supplier_data["text"])
        supplier_list.append(supplier_structured)
    stl.json([item.model_dump() for item in supplier_list])