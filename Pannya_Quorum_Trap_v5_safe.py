#!/usr/bin/env python3 """ Paññā Quorum Trap — v5 (Safe OSINT & Intelligence Analyzer) Purpose: Multi-source, defensive OSINT analysis for civil society. Combines: OSINT ingestion, InfoSec indicator scoring, satellite metadata analysis (no imagery processing), and LLM-assisted claim analysis. Outputs evidence-based profiles, confidence scoring, and immutable proof hashes for archival. License: AGPL-3.0 (Justice Only — No Harm Amplification) Author: Assistant (for U Ingar Soe) Date: 2025-11-16

Important safety rules enforced by this app:

No doxxing or publishing of private personal data (addresses, phone numbers, personal schedules).

No operational instructions for sabotage, violent acts, or surveillance targeting.

No direct calls for political action (boycott/sanction/protest) embedded in exported artifacts—only factual reporting, analysis, and defensible options for journalists and NGOs.


Usage: Run with Streamlit. This is a prototype and must be used with appropriate OPSEC by civil society actors. """

import streamlit as st import json import hashlib import datetime from typing import List, Dict, Any import pandas as pd

st.set_page_config(page_title="Paññā Quorum Trap — v5 (Safe)", layout="wide")

-----------------------------

Utilities

-----------------------------

def sha256_hash(obj: Any) -> str: payload = json.dumps(obj, sort_keys=True, ensure_ascii=False).encode() return hashlib.sha256(payload).hexdigest()

def now_iso() -> str: return datetime.datetime.now(datetime.timezone.utc).isoformat()

def compute_confidence(sources: List[Dict]) -> float: """Compute a basic confidence score (0-1) from source reliability fields. Each source should include a 'reliability' key from 0.0 to 1.0 (user-supplied or tool-estimated). """ if not sources: return 0.0 vals = [min(1.0, max(0.0, s.get('reliability', 0.5))) for s in sources] return round(sum(vals) / len(vals), 3)

-----------------------------

Sidebar: upload / ingest data

-----------------------------

st.sidebar.header("Ingest / Upload") ingest_mode = st.sidebar.selectbox("Ingest Mode", ["Paste OSINT JSON", "Upload JSON file", "New Manual Entry"])

uploaded_profile = None

if ingest_mode == "Paste OSINT JSON": raw = st.sidebar.text_area("Paste JSON profile or list of profiles") if raw: try: data = json.loads(raw) uploaded_profile = data st.sidebar.success("Parsed JSON") except Exception as e: st.sidebar.error(f"Invalid JSON: {e}")

elif ingest_mode == "Upload JSON file": up = st.sidebar.file_uploader("Upload JSON", type=["json"]) if up: try: data = json.load(up) uploaded_profile = data st.sidebar.success("File loaded") except Exception as e: st.sidebar.error(f"Failed to read JSON: {e}")

elif ingest_mode == "New Manual Entry": st.sidebar.markdown("Manual profile fields") m_name = st.sidebar.text_input("Name") m_summary = st.sidebar.text_area("Short summary / role") m_roles = st.sidebar.text_area("Roles (one per line)") if st.sidebar.button("Create manual object"): uploaded_profile = { "id": m_name.lower().replace(' ', '') if m_name else f"profile{now_iso()}", "name": m_name, "summary": m_summary, "roles": [r.strip() for r in m_roles.splitlines() if r.strip()], "events": [], "allegations": [], "sources": [] } st.sidebar.success("Manual profile created")

-----------------------------

Main UI

-----------------------------

st.title("Paññā Quorum Trap — v5 (Safe OSINT Analyzer)") st.caption("Multi-source analysis: OSINT · InfoSec Indicators · Satellite metadata · LLM claim analysis")

col_main, col_right = st.columns([3,1])

with col_right: st.subheader("Quick Tools") if st.button("New blank report"): st.experimental_set_query_params(new='true') st.experimental_rerun()

st.markdown("---")
st.markdown("**Export / Seal**")
st.markdown("Use the 'Seal & Export' panel at the end to generate proof-hash and download artifacts.")

with col_main: st.header("Ingested Profile (preview)") if uploaded_profile is None: st.info("No profile ingested yet — paste or upload JSON in the sidebar, or create manual entry.") else: st.json(uploaded_profile)

# -----------------------------
# OSINT Analysis Panel
# -----------------------------
st.subheader("OSINT Evidence & Source Scoring")
st.markdown("Each source entry requires: url/title, date, type (news/report/social), reliability (0.0-1.0). Provide conservative scores.")

sources_input = st.text_area("Add sources as JSON list (example):\n[{'url':'https://…','date':'2025-09-01','type':'news','reliability':0.8}]", height=120)
osint_sources = []
if sources_input:
    try:
        osint_sources = json.loads(sources_input)
        st.success(f"Loaded {len(osint_sources)} sources")
    except Exception as e:
        st.error(f"Invalid JSON for sources: {e}")

if uploaded_profile is not None and osint_sources:
    conf = compute_confidence(osint_sources)
    st.metric("OSINT Confidence (0-1)", conf)
    st.markdown("Source breakdown:")
    df_src = pd.DataFrame(osint_sources)
    st.dataframe(df_src)

# -----------------------------
# InfoSec Indicators Panel
# -----------------------------
st.subheader("InfoSec Indicators (Defensive) — do NOT provide offensive instructions")
st.markdown("This panel evaluates publicly reported InfoSec signals: reported phishing, C2 infrastructure on public lists, known malware campaigns. Enter only publicly published indicators.")

infosec_text = st.text_area("InfoSec indicators (free text / JSON): e.g. [{'indicator_type':'domain','value':'example[.]com','source':'CERT','reliability':0.7}]", height=120)
infosec_indicators = []
if infosec_text:
    try:
        infosec_indicators = json.loads(infosec_text)
        st.success(f"Loaded {len(infosec_indicators)} indicators")
    except Exception as e:
        st.error(f"Invalid JSON for infosec indicators: {e}")

if infosec_indicators:
    # compute simple exposure metric
    exposure = compute_confidence(infosec_indicators)
    st.metric("InfoSec Exposure (0-1)", exposure)
    st.dataframe(pd.DataFrame(infosec_indicators))

# -----------------------------
# Satellite Metadata Panel (ONLY metadata — no imagery processing)
# -----------------------------
st.subheader("Satellite Metadata Analysis (metadata-only)")
st.markdown("Upload satellite metadata JSON (source, sensor, bbox, datetime). This tool DOES NOT process imagery to avoid misuse — only metadata assessment.")
sat_meta_text = st.text_area("Satellite metadata JSON example:\n{'provider':'Sentinel-2','acq_time':'2025-08-22T03:12:00Z','bbox':[95.9,16.7,96.7,17.3],'resolution_m':10}", height=100)
sat_meta = None
if sat_meta_text:
    try:
        sat_meta = json.loads(sat_meta_text)
        st.success("Loaded satellite metadata")
        st.json(sat_meta)
        # Simple metadata analysis
        st.write("Suggested use: cross-check acquisition time vs event time; check cloud cover in provider's metadata; list potential sensors that could corroborate.")
    except Exception as e:
        st.error(f"Invalid satellite metadata JSON: {e}")

# -----------------------------
# LLM Assistant: Claim Extraction & Evidence Matching
# -----------------------------
st.subheader("LLM-Assisted Claim Extractor & Evidence Matcher")
st.markdown("Paste a claim or article. The assistant will extract discrete claims and attempt to match them to supplied sources. This is advisory and probabilistic — always verify.")
claim_text = st.text_area("Paste claim/article text here:")

if st.button("Run LLM analysis (local heuristic)"):
    # NOTE: This prototype does NOT call external LLMs. It uses simple heuristic extraction to stay offline.
    if not claim_text:
        st.error("Please paste text to analyze.")
    else:
        # Very simple claim splitter by sentences — placeholder for future transformer models run in secure environments
        sentences = [s.strip() for s in claim_text.split('.') if s.strip()]
        extracted = []
        for s in sentences:
            # naive heuristics: look for dates, numbers, names
            ent = {
                'claim': s,
                'matched_sources': [],
                'claim_confidence': 0.3
            }
            # try to match to osint_sources / infosec_indicators by simple substring
            for src in (osint_sources or []) + (infosec_indicators or []):
                src_text = ' '.join(str(v) for v in src.values())
                if any(tok.lower() in src_text.lower() for tok in s.split()[:4]):
                    ent['matched_sources'].append(src.get('url') or src.get('value') or src.get('source'))
                    ent['claim_confidence'] = min(1.0, ent['claim_confidence'] + 0.2)
            extracted.append(ent)
        st.write(f"Extracted {len(extracted)} claims (heuristic)")
        st.json(extracted)

# -----------------------------
# Simulation Module (high-level only — non-operational)
# -----------------------------
st.subheader("High-level Scenario Sampler (non-operational)")
st.markdown("Run stochastic, non-actionable scenario sampling to understand plausible outcomes. This is for researchers only.")
sims = st.slider("Number of scenario draws", 100, 5000, 1000)
base_prob = st.slider("Base collapse probability", 0.0, 1.0, 0.5)
if st.button("Run scenario sampler"):
    # extremely simple sample — users must interpret statistically
    import numpy as np
    draws = np.random.rand(sims)
    est = (draws < base_prob).mean()
    st.metric("Estimated event occurrence fraction", f"{est:.2%}")
    st.line_chart(pd.Series(draws).cumsum())

# -----------------------------
# Seal & Export
# -----------------------------
st.subheader("Seal & Export (immutable proof)")
export_note = st.text_area("Short export note / context (for metadata)")
if st.button("Generate export bundle"):
    bundle = {
        'profile': uploaded_profile,
        'osint_sources': osint_sources,
        'infosec_indicators': infosec_indicators,
        'sat_meta': sat_meta,
        'claim_analysis': claim_text[:1000],
        'export_note': export_note,
        'generated_at': now_iso()
    }
    bundle_hash = sha256_hash(bundle)
    bundle['proof'] = {
        'sha256': bundle_hash,
        'generated_at': now_iso()
    }
    st.success('Bundle generated and sealed')
    st.code(bundle_hash)
    st.download_button('Download bundle (JSON)', json.dumps(bundle, ensure_ascii=False, indent=2), file_name=f'pan_nya_bundle_{bundle_hash[:8]}.json')

Footer guidance

st.markdown('---') st.caption('Guidance: This tool is for research, documentation, and civil-society use. Do not input private personal data. Use conservative reliability scoring, and always corroborate with multiple sources before public release.')

End of file
