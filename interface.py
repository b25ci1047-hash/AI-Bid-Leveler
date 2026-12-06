import streamlit as stl
from pathlib import Path
from core.extraction import extract_document
from core.structuring import structure_buyer, structure_supplier, compare_bids, weights, FinalEval
from core.validation import validate
from core.weighted_scoring import calculate_weighted_scores
import json
import hashlib

stl.title("AI Bid Leveler")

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

if buyer and supplier:
    fingerprint = hashlib.sha256()
    fingerprint.update(buyer.getvalue())
    for file in supplier:
        fingerprint.update(file.getvalue())
    current_fingerprint = fingerprint.hexdigest()
    if (
        "bid_evaluation" not in stl.session_state
        or stl.session_state.get("evaluation_fingerprint")
        != current_fingerprint
    ):
        try:
            with stl.spinner("Processing documents and evaluating bids..."):
                stl.success(f"Buyer file uploaded: {buyer.name}")
                doc = Path("files/buyer")
                doc.mkdir(parents=True, exist_ok=True)
                file_path = doc / Path(buyer.name).name
                file_path.write_bytes(buyer.getvalue())
                buyer_data = extract_document(str(file_path))
                buyer_structured = structure_buyer(buyer_data["text"])
                supplier_list = []
                for file in supplier:
                    stl.success(f"Supplier file uploaded: {file.name}")
                    doc = Path("files/supplier")
                    doc.mkdir(parents=True, exist_ok=True)
                    file_path = doc / Path(file.name).name
                    file_path.write_bytes(file.getvalue())
                    supplier_data = extract_document(str(file_path))
                    supplier_structured = structure_supplier(supplier_data["text"])
                    supplier_list.append(supplier_structured)

                validation_list = []
                for data in supplier_list:
                    validation = compare_bids(buyer_structured, data)
                    final_validation = validate(validation)
                    validation_list.append(final_validation)

                if validation_list:
                    weight = weights(buyer_structured, supplier_list, validation_list)
                    final_scores = calculate_weighted_scores(weight)
                    model_eval = FinalEval(weight, final_scores)

                    stl.session_state["bid_evaluation"] = {
                        "buyer_structured": buyer_structured,
                        "supplier_list": supplier_list,
                        "validation_list": validation_list,
                        "weight": weight,
                        "final_scores": final_scores,
                        "model_eval": model_eval
                    }
                    stl.session_state["evaluation_fingerprint"] = (current_fingerprint)

        except Exception as e:
            stl.error("An error occurred during evaluation.")
            stl.exception(e)


if "bid_evaluation" in stl.session_state:
    saved_evaluation = stl.session_state["bid_evaluation"]
    buyer_structured = saved_evaluation["buyer_structured"]
    supplier_list = saved_evaluation["supplier_list"]
    validation_list = saved_evaluation["validation_list"]
    weight = saved_evaluation["weight"]
    final_scores = saved_evaluation["final_scores"]
    model_eval = saved_evaluation["model_eval"]
    stl.subheader("Supplier Scoring")
    stl.json(final_scores)
    stl.subheader("Final Evaluation")
    stl.json(model_eval.model_dump())

    stl.write("Do you want to save the files used by the model for evaluation?")
    if stl.button("YES"):
        stl.session_state["show_downloads"] = True
    if stl.session_state.get("show_downloads", False):
        files_to_save = {
            "buyer_structured.json": buyer_structured.model_dump_json(indent=4),
            "supplier_structured.json":json.dumps([item.model_dump() for item in supplier_list], indent=4),
            "validation_results.json":json.dumps([item.model_dump() for item in validation_list], indent=4),
            "weighted_evaluation.json":weight.model_dump_json(indent=4),
            "weighted_scores.json":json.dumps(final_scores, indent=4)
        }
        for filename, content in files_to_save.items():
            stl.download_button(
                label=f"Download {filename}",
                data=content,
                file_name=filename,
                mime="application/json",
                key=f"download_{filename}"
            )