import json
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY is missing. Add it to Streamlit Secrets or your local .env file."
    )

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
client = genai.Client(api_key=API_KEY)


def judge(idea: str, audience: str, constraints: str, reports: dict[str, str], mode: str) -> dict:
    prompt = {
        "idea": idea,
        "audience": audience,
        "constraints": constraints,
        "agent_reports": reports,
        "requested_mode": mode,
        "instructions": (
            "Return ONLY valid JSON. Evaluate both modes unless requested_mode is a single mode. "
            "Scores are integers 0-10 for problem_severity, demand_evidence, market_access, "
            "differentiation, feasibility, economics, founder_fit. Give overall_score 0-100 "
            "as a reasoned weighted score. Include verdict, risks (array), next_steps (array), "
            "and score rationale. Do not fabricate facts or treat web snippets as proof. "
            "Schema: {executive_summary:string,evaluations:{solo_founder:{overall_score:number,"
            "verdict:string,scores:object,risks:array,next_steps:array},classic_startup:{...}}}"
        ),
    }
    response = client.models.generate_content(
        model=MODEL,
        contents=json.dumps(prompt, ensure_ascii=False),
        config=types.GenerateContentConfig(
            system_instruction="You are an independent startup evaluation committee and judge.",
            temperature=0.2,
            response_mime_type="application/json",
        ),
    )
    if not response.text:
        raise RuntimeError("Gemini returned an empty evaluation. Please try again.")
    return json.loads(response.text)
