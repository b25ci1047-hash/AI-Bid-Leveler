import base64
import tempfile
import time
from pathlib import Path
from fastmcp import FastMCP, Context
from fastmcp.apps.file_upload import FileUpload
from core.extraction import extract_document
from core.structuring import structure_buyer, structure_supplier, compare_bids, weights, FinalEval
from core.validation import validate
from core.weighted_scoring import calculate_weighted_scores

mcp = FastMCP("AI Bid Leveler")

class CompleteFileUpload(FileUpload):
    def on_read(self, name: str, ctx: Context) -> dict:
        scope = self._get_scope_key(ctx)
        with self._store_lock:
            self._prune_expired(time.monotonic())
            session_files = self._store.get(scope, {})
            if name not in session_files:
                raise ValueError(
                    f"File {name!r} not found. "
                    f"Available files: {list(session_files.keys())}"
                )
            entry = session_files[name]
        return {
            "name": entry["name"],
            "size": entry["size"],
            "type": entry["type"],
            "uploaded_at": entry["uploaded_at"],
            "content_base64": entry["data"]
        }
upload_provider = CompleteFileUpload(
    name="BidDocuments",
    max_file_size=20 * 1024 * 1024,
    title="Upload Bid Documents",
    description="Upload one buyer RFQ and all supplier quotations.",
    drop_label="Drop PDF, DOCX or XLSX files here"
)
mcp.add_provider(upload_provider)
SUPPORTED_FORMATS = {".pdf", ".docx", ".xlsx"}

def extract_uploaded_file(filename: str, ctx: Context) -> str:
    path = Path(filename)
    if path.suffix.lower() not in SUPPORTED_FORMATS:
        raise ValueError(f"Unsupported file format: {filename}")
    file_data = upload_provider.on_read(filename, ctx)
    file_bytes = base64.b64decode(file_data["content_base64"], validate=True)
    if not file_bytes:
        raise ValueError(f"Empty document: {filename}")
    with tempfile.TemporaryDirectory() as temp_dir:
        file_path = Path(temp_dir) / path.name
        file_path.write_bytes(file_bytes)
        extracted_data = extract_document(str(file_path))
    return extracted_data["text"]


@mcp.tool()
def evaluate_bids(buyer_filename: str, supplier_filenames: list[str], ctx: Context) -> dict:
    """
    Evaluate uploaded supplier quotations against an uploaded buyer RFQ.
    First upload documents using the BidDocuments file manager.
    Inputs:
    - buyer_filename: Uploaded buyer RFQ filename.
    - supplier_filenames: List of uploaded supplier quotation filenames.
    Supports PDF, DOCX and XLSX.
    Returns structured buyer and supplier information,
    validation results, weighted scores and final recommendation.
    """
    if not supplier_filenames:
        raise ValueError("Upload at least one supplier quotation.")
    
    buyer_text = extract_uploaded_file(buyer_filename, ctx)
    if not buyer_text.strip(): raise ValueError("Buyer document contains no extractable text.")
    supplier_texts = []
    for filename in supplier_filenames:
        text = extract_uploaded_file(filename, ctx)
        if not text.strip(): raise ValueError(f"No extractable text in {filename}.")
        supplier_texts.append(text)
    buyer = structure_buyer(buyer_text)
    suppliers = [structure_supplier(text) for text in supplier_texts]

    validation_list = []
    for supplier in suppliers:
        comparison = compare_bids(buyer, supplier)
        validation_result = validate(comparison)
        validation_list.append(validation_result)

    evaluation = weights(buyer, suppliers, validation_list)
    scores = calculate_weighted_scores(evaluation)
    final_evaluation = FinalEval(evaluation, scores)
    
    return {
        "buyer": buyer.model_dump(mode="json"),
        "suppliers": [item.model_dump(mode="json") for item in suppliers],
        "validation_results": [item.model_dump(mode="json") for item in validation_list],
        "evaluations": evaluation.model_dump(mode="json"),
        "scores": scores,
        "final_evaluation": final_evaluation.model_dump(mode="json")
    }


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8000
    )