
import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"

def evaluate_fit(resume_data, job_desc):
    prompt = f"""
Given the following job description and resume, evaluate how well the resume fits.

Job Description:
{job_desc}

Resume:
Name: {resume_data['name']}
Skills: {', '.join(resume_data['skills'])}
Education: {', '.join(resume_data['education'])}
Experience: {', '.join(resume_data['experience'])}

Respond in this JSON format exactly:
{{
  "name": "...",
  "skills": [...],
  "score": number,
  "fit_summary": "..."
}}
"""

    response = requests.post(OLLAMA_URL, json={
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    })

    output = response.json()["response"]

    try:
        json_start = output.index("{")
        json_end = output.rindex("}") + 1
        return json.loads(output[json_start:json_end])
    except:
        return {
            "name": resume_data['name'],
            "skills": resume_data['skills'],
            "score": 0,
            "fit_summary": "Could not parse evaluation from model output."
        }

def get_job_description(path):
    with open(path, "r") as f:
        return f.read()
