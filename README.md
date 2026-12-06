# HC-05 Frontline Health-Worker Companion (ZENITH'26, Healthcare)

**Status: early starter code. The full solution is not implemented yet.**

| Part | Status |
|---|---|
| Danger-sign gate | 8 rules (pregnancy bleeding, fits/headache, bleeding after delivery, reduced movement, water leaking, fever; newborn convulsions and danger signs). Keyword based, not clinically validated |
| Emergency plans | One per gate rule, condensed from NHSRC, NHM MCP guide and NHM Meghalaya ANC guideline |
| Protocol answers | ORS, immunisation schedule, ANC schedule, pregnancy danger signs, BP in pregnancy, newborn danger signs (see SOURCES.md) |
| BM25 search with citation, refusal, Streamlit screen | Basic version |
| Visit prioritizer | Code only, not connected to the screen or a register |
| FAISS semantic search, quantized CPU LLM | Planned |
| evaluate.py and profile.py | Scripts added; run on a small self-written set only |

Not for medical use.

## Run
    pip install -r requirements.txt
    python -m app.gate "7th month pregnant lady ko heavy bleeding ho rahi hai"
    python -m pytest -q
    python -m app.pipeline "ORS kaise banaye"
    streamlit run streamlit_app.py

AI assistance: Claude was used to draft this starter code.
