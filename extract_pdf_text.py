import fitz  # PyMuPDF

pdf_path = "C:\\Users\\msngb\\Downloads\\HHSRS_OperatingGuidance_Cladding.pdf"      # Replace with your actual PDF filename
output_path = "C:\\Users\\msngb\\Downloads\\HHSRS_OperatingGuidance_Cladding_output.txt"      # The extracted text will be saved here

with fitz.open(pdf_path) as doc:
    full_text = ""
    for page in doc:
        full_text += page.get_text()
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(full_text)

print(f"Done! All PDF text written to {output_path}")
