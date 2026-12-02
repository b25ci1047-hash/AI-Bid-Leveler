from core.extraction import extract_document

file_path = "supplier.docx"

result = extract_document(file_path)

print("File name:", result["file_name"])
print("File type:", result["file_type"])

print("\n Extracted Information:")
print(result["text"])
