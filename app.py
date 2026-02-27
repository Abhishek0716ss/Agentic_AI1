import json
import streamlit as st
from pathlib import Path

from rag.chunker import chunk_grants
from rag.embedder import embed
from rag.vector_store import VectorStore

from agents.profile_agent import structure_profile
from agents.retrieval_agent import retrieve_schemes
from agents.eligibility_agent import evaluate
from agents.risk_agent import classify_risk
from agents.explanation_agent import generate_explanation

from cloud.sheets_logger import log_to_sheet

# Load corpus safely
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "grant_corpus.json"

with open(DATA_PATH) as f:
    grants = json.load(f)

chunks, metadata = chunk_grants(grants)
embeddings = embed(chunks)

vector_store = VectorStore(len(embeddings[0]))
vector_store.add(embeddings, metadata)

st.title("🏛 FinClarify AI — Grant Eligibility Agent")

sector = st.text_input("Sector")
years = st.number_input("Years Since Registration", min_value=0)
turnover = st.number_input("Annual Turnover", min_value=0)
dpiit = st.checkbox("DPIIT Registered")

if st.button("Evaluate"):

    profile = structure_profile({
        "sector": sector,
        "years": years,
        "turnover": turnover,
        "dpiit": dpiit
    })

    schemes = retrieve_schemes(profile, vector_store)

    if not schemes:
        st.warning("No relevant schemes found.")
    else:
        result = evaluate(profile, schemes)
        result = classify_risk(result)

        explanation = generate_explanation(profile, result)

        log_to_sheet(profile, result)

        st.subheader("Structured Decision")
        st.json(result)

        st.subheader("Explanation")
        st.write(explanation)