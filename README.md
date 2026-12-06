# VentureLab AI

Multi-agent business idea evaluator comparing two operating models:

- **Solo Founder:** bootstrapping, founder time, narrow niche, first revenue.
- **Classic Startup:** venture-scale market, defensibility, capital needs, scalability.

## Features

- Six specialist agents plus an independent judge.
- Optional live web research using Tavily.
- Side-by-side scores, verdicts, risks, next steps, and agent reports.
- Research source URLs retained and shown in the interface.
- Explicit treatment of estimates and assumptions.

## Quick start

```bash
git clone https://github.com/kaushalkacchway-hue/venturelab-ai.git
cd venturelab-ai
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env
```

Add your API keys to `.env`, then launch:

```bash
streamlit run app.py
```

## Architecture

```text
Streamlit UI -> Orchestrator
  -> optional Tavily web research
  -> Market / Competitor / Financial / Feasibility agents
  -> Solo Founder / Classic Startup advisors
  -> Independent judge -> JSON evaluation
```

## Configuration

- `OPENAI_API_KEY` is required.
- `TAVILY_API_KEY` is optional. Without it, evaluation has less current external evidence.
- `OPENAI_MODEL` defaults to `gpt-4.1-mini`.

## Important limitations

This is an MVP, not a due-diligence system. Search snippets may be incomplete or stale. Market sizing, pricing, costs, and scores are estimates unless independently verified. Validate demand through customer interviews and willingness-to-pay tests before acting.
