# VentureLab AI

Multi-agent business idea evaluator comparing two operating models:

- **Solo Founder:** bootstrapping, founder time, narrow niche, first revenue.
- **Classic Startup:** venture-scale market, defensibility, capital needs, scalability.

## Features

- Six specialist agents plus an independent judge, powered by Google Gemini.
- Optional live web research using Tavily.
- Side-by-side scores, verdicts, risks, next steps, and agent reports.
- Research source URLs retained and shown in the interface.
- Explicit treatment of estimates and assumptions.

## Run locally

```bash
git clone https://github.com/kaushalkacchway-hue/venturelab-ai.git
cd venturelab-ai
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env
```

Create a Gemini API key in Google AI Studio at https://aistudio.google.com/apikey and add it to `.env`, then launch:

```bash
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Push this repository to GitHub.
2. Sign in at https://share.streamlit.io/ and open the VentureLab AI app.
3. In the app's **Manage app → Settings → Secrets**, replace the old OpenAI settings with:

```toml
GEMINI_API_KEY = "your-gemini-api-key"
GEMINI_MODEL = "gemini-3.5-flash-lite"
TAVILY_API_KEY = "your-tavily-api-key"
```

4. Save and allow the app to restart. Keep API keys out of GitHub and never commit your local `.env` file.

The Tavily key is optional; without it, the agents evaluate the idea without live external research. Gemini API availability, free-tier quotas, and rate limits depend on Google's current terms and the selected model.

## Architecture

```text
Streamlit UI -> Orchestrator
  -> optional Tavily web research
  -> Market / Competitor / Financial / Feasibility agents
  -> Solo Founder / Classic Startup advisors
  -> Gemini-powered independent judge -> JSON evaluation
```

## Configuration

- `GEMINI_API_KEY` is required.
- `GEMINI_MODEL` defaults to `gemini-3.5-flash-lite`.
- `TAVILY_API_KEY` is optional. Without it, evaluation has less current external evidence.

## Testing

A GitHub Actions workflow runs Python syntax compilation on each push and pull request. A live end-to-end evaluation requires a valid Gemini API key and may be subject to provider quotas or charges.

## Important limitations

This is an MVP, not a due-diligence system. Search snippets may be incomplete or stale. Market sizing, pricing, costs, and scores are estimates unless independently verified. Validate demand through customer interviews and willingness-to-pay tests before acting.
