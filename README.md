# Resume Analysis Agent

A Python-based tool to extract, parse, and evaluate resumes against job descriptions using LLMs.

## Features

- Extracts structured data (skills, education, experience) from PDFs
- Matches resume with job description using LLMs
- Gives a fit score and summary
- Designed for AI-based hiring tools and personal use

## 📂 Folder Structure

resume_analysis_agent/
│
├── app.py # Main Flask app
├── utils/
│ ├── extractor.py # Resume parsing logic
│ ├── evaluator.py # LLM scoring and evaluation
├── resumes/ # Upload your resumes here
├── sample_job_description.txt
├── requirements.txt
└── README.md


Sample Output

{
  "name": "Jane Smith",
  "skills": ["Python", "LLMs", "Flask"],
  "score": 86,
  "fit_summary": "Strong alignment in AI/ML areas. Could improve on cloud experience."
}

LLMs Used

Ollama 