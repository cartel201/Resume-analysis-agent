
import fitz  # PyMuPDF
import re

def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    return " ".join(page.get_text() for page in doc)

def extract_fields(text):
    name = re.findall(r"Name[:\-]?\s*(\w+\s*\w+)", text, re.IGNORECASE)
    skills = re.findall(r"Skills[:\-]?\s*(.+)", text, re.IGNORECASE)
    education = re.findall(r"(B\.Tech|M\.Tech|BSc|MSc|Bachelor|Master)", text, re.IGNORECASE)
    experience = re.findall(r"\b\d{1,2}\+?\s*(years|yrs)", text, re.IGNORECASE)

    return {
        "name": name[0] if name else "Unknown",
        "skills": re.split(r",\s*|\s+", skills[0]) if skills else [],
        "education": education,
        "experience": experience
    }
