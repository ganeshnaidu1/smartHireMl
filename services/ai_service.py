import os
from openai import AzureOpenAI
from dotenv import load_dotenv
import json

load_dotenv()

client = AzureOpenAI(
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_KEY"),
)

DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")

def extract_resume_data(resume_text: str) -> dict:
    """
    Returns: {name, email, skills, experience, summary}
    """
    prompt = f"""Extract the following information from this resume and return ONLY a valid JSON object:

Resume Text:
{resume_text[:3000]}

Return JSON with this exact structure:
{{
  "name": "candidate full name",
  "email": "email address",
  "phone": "phone number",
  "skills": ["skill1", "skill2", "skill3"],
  "experience": ["job title 1", "job title 2"],
  "summary": "brief 2-sentence professional summary"
}}

If any field is not found, use empty string or empty array. Return ONLY the JSON, no other text.
"""

    try:
        response = client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are a resume parser. Extract structured data and return valid JSON only."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=1000,
            temperature=0.3,
            model=DEPLOYMENT
        )
        
        result = response.choices[0].message.content.strip()
        # Remove markdown code blocks if present
        if result.startswith("```json"):
            result = result[7:]
        if result.startswith("```"):
            result = result[3:]
        if result.endswith("```"):
            result = result[:-3]
        
        data = json.loads(result.strip())
        return data
    except Exception as e:
        print(f"Error extracting resume data: {e}")
        # Fallback to basic extraction
        return {
            "name": "Unknown",
            "email": "",
            "phone": "",
            "skills": [],
            "experience": [],
            "summary": resume_text[:200]
        }

def calculate_match_score(candidate: dict, job: dict) -> float:
    """
    Use GPT-4o-mini to intelligently score how well a candidate matches a job.
    Returns: score between 0.0 and 1.0
    """
    prompt = f"""You are a technical recruiter. Score how well this candidate matches the job requirements.

Job:
Title: {job.get('title', '')}
Description: {job.get('description', '')}
Required Skills: {', '.join(job.get('skills', []))}

Candidate:
Name: {candidate.get('name', '')}
Skills: {', '.join(candidate.get('skills', []))}
Experience: {', '.join(candidate.get('experience', []))}
Summary: {candidate.get('summary', '')}

Return ONLY a number between 0 and 100 representing the match percentage. No explanation, just the number.
Example: 85
"""

    try:
        response = client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are a recruiting AI that scores candidate-job matches. Return only a number 0-100."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=10,
            temperature=0.2,
            model=DEPLOYMENT
        )
        
        score_text = response.choices[0].message.content.strip()
        score = float(score_text) / 100.0  # Convert to 0.0-1.0
        return min(max(score, 0.0), 1.0)  # Clamp between 0 and 1
    except Exception as e:
        print(f"Error calculating match score: {e}")
        # Fallback to simple keyword matching
        job_keywords = set(' '.join(job.get('skills', [])).lower().split())
        cand_keywords = set(' '.join(candidate.get('skills', [])).lower().split())
        if not job_keywords:
            return 0.5
        intersection = job_keywords & cand_keywords
        return len(intersection) / len(job_keywords) if job_keywords else 0.0
