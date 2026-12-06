from .agents import ask_agent
from .research import web_research
from .scoring import judge

def evaluate_idea(idea: str, audience: str = "", constraints: str = "", use_web: bool = True, mode: str = "Compare both") -> dict:
    research = []
    if use_web:
        for query in (
            f"{idea} market demand customers industry trends",
            f"{idea} competitors alternatives pricing",
        ):
            research.extend(web_research(query, max_results=4))

    reports = {}
    for agent in ("market_researcher", "competitor_analyst", "financial_analyst", "feasibility_analyst"):
        reports[agent] = ask_agent(agent, idea, audience, constraints, research)

    shared = "\\n\\n".join(f"{name}: {content}" for name, content in reports.items())
    reports["solo_advisor"] = ask_agent("solo_advisor", idea, audience, constraints, research, shared)
    reports["startup_strategist"] = ask_agent("startup_strategist", idea, audience, constraints, research, shared)

    verdict = judge(idea, audience, constraints, reports, mode)
    return {
        **verdict,
        "agent_reports": reports,
        "research_sources": [{"title": x.get("title"), "url": x.get("url")} for x in research if x.get("url")],
    }
