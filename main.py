
from utils.extractor import extract_text_from_pdf, extract_fields
from utils.evaluator import evaluate_fit, get_job_description
import glob
import json

def run_analysis():
    resumes = glob.glob("resumes/*.pdf")
    job_desc = get_job_description("job_description.txt")

    for resume_path in resumes:
        print(f"\n🔍 Analyzing: {resume_path}")
        text = extract_text_from_pdf(resume_path)
        data = extract_fields(text)
        result = evaluate_fit(data, job_desc)
        print(json.dumps(result, indent=2))

if __name__ == "__main__":
    run_analysis()
