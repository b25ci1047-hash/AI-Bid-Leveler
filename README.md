# AI Bid Leveler

**AI-powered supplier quotation evaluation and comparison**

AI Bid Leveler is an AI-powered procurement evaluation system that analyses supplier quotations against buyer requirements.

It extracts information from procurement documents, structures buyer requirements and supplier offers, compares quotations, validates compliance, and calculates weighted evaluation scores.

The system combines Gemini-powered document understanding with Python-based validation and scoring to produce structured, evidence-supported supplier evaluations.

## Features

- **Document Extraction:** Extracts information from PDF, DOCX, and XLSX documents.
- **Buyer Requirement Structuring:** Identifies products, quantities, specifications, and evaluation priorities.
- **Supplier Quotation Structuring:** Extracts quoted products, quantities, prices, and supplier offers.
- **Bid Comparison:** Compares supplier quotations against individual buyer requirements.
- **Validation:** Identifies compliance, deviations, missing information, and uncertain claims.
- **Evidence Traceability:** Associates extracted information and evaluation results with supporting document references.
- **Weighted Evaluation:** Evaluates suppliers using buyer-defined or inferred evaluation weights.
- **Automated Scoring:** Calculates criterion scores and weighted supplier scores using Python.
- **Final Evaluation:** Generates comparative summaries and supplier recommendations.
- **MCP Integration:** Exposes the evaluation pipeline through an MCP server for AI agent integration.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.12 |
| User Interface | Streamlit |
| AI Model | Gemini 3.5 Flash Lite |
| AI Integration | Google GenAI SDK |
| Structured Data | Pydantic |
| PDF Extraction | PyPDF |
| Word Extraction | python-docx |
| Excel Extraction | openpyxl |
| Agent Integration | FastMCP |
| Configuration | python-dotenv |

## Project Structure

```text
AI-Bid-Leveler/
│
├── core/
│   ├── __init__.py
│   ├── classes.py
│   ├── extraction.py
│   ├── structuring.py
│   ├── validation.py
│   └── weighted_scoring.py
│
├── sampleDOC/
│   ├── Buyer.pdf
│   ├── Supplier_S1.pdf
│   ├── Supplier_S2.pdf
│   └── Supplier_S3.pdf
│
├── .gitignore
├── interface.py
├── mcp_server.py
├── requirements.txt
└── README.md
```

## Sample Documents

The `sampleDOC/` directory contains example procurement documents for exploring and testing AI Bid Leveler.

It includes:

- **Buyer:** Contains product requirements, quantities, specifications, and evaluation priorities.
- **Supplier S1:** Provides a supplier offer for comparison against the buyer's requirements.
- **Supplier S2:** Provides another quotation for comparative evaluation.
- **Supplier S3:** Provides an additional quotation for evaluating multiple suppliers.

These samples demonstrate how the system processes buyer requirements and supplier quotations.

They can be used to explore:

- Document extraction and structured information generation.
- Product and requirement matching.
- Supplier quotation comparison.
- Compliance and deviation identification.
- Missing information and human-review flags.
- Evidence-supported weighted evaluation.
- Final supplier evaluation.

The sample documents are intended for demonstration and testing purposes.

## Core Modules

### 1. `extraction.py`

Extracts text from PDF, DOCX, and XLSX documents.

### 2. `classes.py`

Defines Pydantic models for buyers, suppliers, evidence, validation, and evaluations.

### 3. `structuring.py`

Contains the Gemini-powered processing stages:

- `structure_buyer()` – Extracts buyer requirements and evaluation priorities.
- `structure_supplier()` – Structures supplier quotations and offers.
- `compare_bids()` – Compares supplier offers against buyer requirements.
- `weights()` – Evaluates suppliers against evaluation criteria.
- `FinalEval()` – Generates the final evaluation and recommendation.

### 4. `validation.py`

Validates numerical comparisons and determines supplier compliance statuses.

### 5. `weighted_scoring.py`

Calculates individual criterion scores, weighted supplier scores, and score coverage.

### 6. `interface.py`

Provides the Streamlit interface for document uploads and evaluation results.

### 7. `mcp_server.py`

Exposes the bid evaluation pipeline through a FastMCP server.

Supports document uploads through the integrated file manager.

## System Workflow

```text
       Buyer RFQ
           |
    Supplier Quotations
           |
           v
    Document Extraction
           |
           v
     Gemini Structuring
           |
     +-----+-----+
     |           |
     v           v
 Buyer Data  Supplier Data
     |           |
     +-----+-----+
           |
           v
      Bid Comparison
           |
           v
        Validation
           |
           v
    Weighted Evaluation
           |
           v
      Python Scoring
           |
           v
     Final Evaluation
           |
           v
     Structured Results
```

## Getting Started

### Prerequisites

- Python 3.12 or later
- Git
- Google Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/b25ci1047-hash/AI-Bid-Leveler.git

cd AI-Bid-Leveler
```

### 2. Create a Virtual Environment

```bash
py -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Obtain an API key through Google AI Studio.


### 5. Run the Streamlit Application

```bash
py -m streamlit run interface.py
```

The application will open in your browser.

## Using the Application

1. Open the Streamlit application.
2. Upload the sample buyer RFQ.
3. Upload the sample supplier quotations.
4. Start the evaluation process.
5. Review extracted buyer and supplier information.
6. Examine supplier comparisons and validation results.
7. View weighted evaluations and calculated scores.
8. Review the final evaluation and recommendation.
9. Download generated evaluation results as JSON files.

## MCP Server Integration

AI Bid Leveler also exposes its evaluation pipeline through MCP.

Start the MCP server:

```bash
py mcp_server.py
```

The server uses Streamable HTTP transport.

**Local MCP endpoint:**

```text
http://127.0.0.1:8000/mcp
```

### Evaluation Tool: `evaluate_bids`

The main evaluation tool accepts:

- `buyer_filename`: Name of the uploaded buyer document.
- `supplier_filenames`: Names of uploaded supplier quotations.

Upload documents through the `BidDocuments` file manager before evaluation.

Supported document formats:

- PDF
- DOCX
- XLSX

The tool returns structured buyer information, supplier information, validation results, weighted evaluations, calculated scores, and final recommendations.

Supporting file-management tools handle document uploads and retrieval.

The configured endpoint is local and is not publicly hosted.

## Evaluation and Scoring

The system evaluates suppliers against buyer-defined or inferred criteria.

Evaluation can include:

- Price and landed cost.
- Delivery time.
- Technical specifications.
- Payment terms.
- Other relevant buyer evaluation criteria.

Numerical criteria use direction-based min-max normalization.

- **Lower:** Lower numerical values receive higher scores.
- **Higher:** Higher numerical values receive higher scores.
- **Boolean:** Uses the supplied evaluation score on a 0–100 scale.

Python calculates weighted supplier scores using criterion weights.

Missing and uncertain evaluations are excluded from available weighted scores.

Score coverage indicates the proportion of total evaluation weight represented by available scores.

## Evidence and Human Review

Evidence traceability is incorporated throughout document extraction and supplier evaluation.

- Extracted information includes supporting document references.
- Comparisons use relevant buyer and supplier evidence.
- Missing information is not automatically treated as compliance.
- Uncertain comparisons can be flagged for human review.
- Confidence values communicate evaluation reliability.
- Final evaluations summarize findings from previous stages.

AI-generated evaluations should be reviewed before procurement decisions are finalized.

## Limitations

- Extraction depends on readable document content.
- Scanned PDFs without extractable text are not OCR-processed.
- DOCX extraction does not guarantee original page-number preservation.
- XLSX extraction depends on available worksheet content.
- Inferred evaluation weights depend on buyer-document information.
- Numerical comparisons require compatible units and pricing bases.
- Gemini API availability and usage limits may affect processing.
- The MCP endpoint requires a running server and is local by default.

## Future Improvements

- OCR support for scanned procurement documents.
- Improved extraction of complex tables and document layouts.
- More robust evidence verification and source referencing.
- Expanded evaluation criteria and scoring configurations.
- Enhanced evaluation reports and visualizations.
- Integration with external procurement and AI agent platforms.

## License

No license has currently been specified for this project.