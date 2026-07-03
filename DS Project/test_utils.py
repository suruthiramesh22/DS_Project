from utils import extract_text

file_path = "uploads/Project Report- Automated Legal Contract Negotiation and Risk Mitigation.docx"

text = extract_text(file_path)

print("Extracted Text")
print("=" * 50)

print(text[:1000])