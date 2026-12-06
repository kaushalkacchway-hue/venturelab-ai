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

AGENTS = {
    "market_researcher": "You are a skeptical market researcher. Assess customer pain, urgency, demand signals, market size logic, and evidence quality. Separate facts from assumptions.",
    "competitor_analyst": "You are a competitive intelligence analyst. Identify direct and indirect alternatives, substitutes, differentiation, switching costs, and incumbent responses.",
    "financial_analyst": "You are a startup finance analyst. Estimate plausible pricing, costs, gross margin, revenue paths, capital needs, and unit-economics unknowns. Label estimates clearly.",
    "feasibility_analyst": "You are a product and operations lead. Assess MVP scope, technical complexity, distribution difficulty, operational burden, dependencies, and execution risks.",
    "solo_advisor": "You advise resource-constrained solo founders. Prioritize paid pilots, narrow niches, low burn, founder-led sales, service-assisted MVPs, and time to first revenue.",
    "startup_strategist": "You advise venture-scale startups. Assess market size, defensibility, network effects, capital intensity, speed, scalability, and credible venture outcomes.",
}


def ask_agent(name: str, idea: str, audience: str, constraints: str, research: list[dict], prior: str = "") -> str:
    payload = {
        "idea": idea,
        "target_customer": audience or "Not specified; infer cautiously",
        "founder_constraints": constraints or "Not specified",
        "web_research": research,
        "other_agent_findings": prior,
    }
    response = client.models.generate_content(
        model=MODEL,
        contents=json.dumps(payload, ensure_ascii=False),
        config=types.GenerateContentConfig(
            system_instruction=AGENTS[name] + " Be concise, practical, and explicit about uncertainty.",
            temperature=0.3,
        ),
    )
    text = response.text
    if not text:
        raise RuntimeError(f"Gemini returned an empty response for agent: {name}")
    return text.strip()
