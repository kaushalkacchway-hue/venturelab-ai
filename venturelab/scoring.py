import json
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()
MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")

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
    response = client.chat.completions.create(
        model=MODEL,
        temperature=0.2,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": "You are an independent startup evaluation committee and judge."},
            {"role": "user", "content": json.dumps(prompt, ensure_ascii=False)},
        ],
    )
    return json.loads(response.choices[0].message.content)
