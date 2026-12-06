import os

import streamlit as st
from dotenv import load_dotenv

# Load local .env values before importing modules that initialize API clients.
load_dotenv()
try:
    for key in ("OPENAI_API_KEY", "TAVILY_API_KEY", "OPENAI_MODEL"):
        if key in st.secrets and not os.getenv(key):
            os.environ[key] = str(st.secrets[key])
except Exception:
    # No Streamlit secrets file is expected during ordinary local development.
    pass

from venturelab.orchestrator import evaluate_idea

st.set_page_config(page_title="VentureLab AI", page_icon="🚀", layout="wide")
st.title("🚀 VentureLab AI")
st.caption("A multi-agent business idea evaluator for solo founders and venture-scale startups.")

with st.sidebar:
    st.header("Research settings")
    use_web = st.toggle("Enable live web research", value=True)
    st.caption("Live research uses Tavily when TAVILY_API_KEY is configured.")
    st.divider()
    st.markdown("**Specialist agents**")
    st.write("🧠 Market researcher · 🔎 Competitor analyst")
    st.write("💸 Financial analyst · 🛠️ Feasibility analyst")
    st.write("🧑‍🚀 Solo-founder advisor · 📈 Startup strategist · ⚖️ Judge")

idea = st.text_area("Describe your business idea", placeholder="Example: A WhatsApp-based appointment and reminder tool for independent clinics...", height=150)
audience = st.text_input("Target customer (optional)", placeholder="e.g. independent clinics in India")
constraints = st.text_input("Founder constraints (optional)", placeholder="e.g. solo founder, 8 hours/week, ₹50,000 budget")
mode = st.radio("Evaluation mode", ["Compare both", "Solo Founder", "Classic Startup"], horizontal=True)

if st.button("Evaluate business idea", type="primary", disabled=not idea.strip()):
    with st.spinner("Specialist agents are researching and evaluating the opportunity..."):
        try:
            st.session_state["evaluation"] = evaluate_idea(idea.strip(), audience.strip(), constraints.strip(), use_web, mode)
        except Exception as exc:
            st.error(f"Evaluation failed: {exc}")
            st.info("Check OPENAI_API_KEY and, for live research, TAVILY_API_KEY.")

result = st.session_state.get("evaluation")
if result:
    st.divider()
    st.subheader("Executive verdict")
    st.markdown(result.get("executive_summary", "No summary returned."))
    sources = result.get("research_sources", [])
    if sources:
        with st.expander("Research sources"):
            for source in sources:
                label = source.get("title") or source.get("url")
                st.markdown(f"- [{label}]({source.get('url')})")
    evaluations = result.get("evaluations", {})
    keys = ["solo_founder", "classic_startup"] if mode == "Compare both" else (["solo_founder"] if mode == "Solo Founder" else ["classic_startup"])
    cols = st.columns(len(keys))
    for col, key in zip(cols, keys):
        data = evaluations.get(key, {})
        with col:
            st.markdown("### " + ("Solo Founder" if key == "solo_founder" else "Classic Startup"))
            score = max(0, min(100, int(data.get("overall_score", 0))))
            st.metric("Opportunity score", f"{score}/100")
            st.progress(score / 100)
            st.markdown(data.get("verdict", ""))
            st.markdown("**Score breakdown**")
            for label, value in data.get("scores", {}).items():
                st.write(f"{label.replace('_', ' ').title()}: **{value}/10**")
            st.markdown("**Risks**")
            for item in data.get("risks", []):
                st.markdown(f"- {item}")
            st.markdown("**Next steps**")
            for item in data.get("next_steps", []):
                st.markdown(f"- {item}")
    with st.expander("Specialist agent reports"):
        for name, report in result.get("agent_reports", {}).items():
            st.markdown(f"#### {name.replace('_', ' ').title()}")
            st.markdown(report)
    st.caption("AI scores are hypotheses, not proof of customer demand. Validate with real customers.")
