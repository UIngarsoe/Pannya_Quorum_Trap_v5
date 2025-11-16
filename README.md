Paññā Quorum Trap — v5  
Safe OSINT & Intelligence Analyzer  
License: AGPL‑3.0 | Date: 2025‑11‑16  
Author: U Ingar Soe + VIC Human‑AI Alliance  

---

🧠 Overview  
Paññā Quorum Trap v5 is an open‑source intelligence platform designed for civil‑society use. It combines OSINT, InfoSec indicator analysis, satellite metadata review and lightweight claim‑extraction logic to support documentation, accountability and research in high‑risk environments.  
This tool is built with defense and transparency in mind — **not** for operational targeting or violence.

---

✔ Key Features  
- Profile ingestion (upload JSON or manual entry)  
- Source intake with reliability scoring (0.0‑1.0)  
- InfoSec indicators panel (publicly documented infrastructure, domains)  
- Satellite metadata ingest (no imagery processing)  
- Lightweight claim‑extraction module (heuristic assisted)  
- Scenario sampler for non‑operational modelling  
- Immutable “seal & export” bundle with SHA‑256 proof hash  
- Streamlit interface — deployable in low‑bandwidth environments  

---

 🚨 Safety & Ethical Guidelines  
This project adheres to strict principles of responsible research:  
- **No doxxing**: Do not publish personal identifying information such as phone numbers, addresses or private schedules.  
- **No instructions for violence or sabotage**: This is an analysis tool, not a campaign or operations platform.  
- **Evidence‐based only**: All claims must be backed by publicly verifiable sources — include URLs, dates, reliability ratings.  
- **Defensive posture**: InfoSec module is for documenting exposure, not guiding attack.  
- **Open licensing (AGPL‑3.0)**: Ensures transparency, allows sharing and collaboration for justice‑oriented work.

---

🔧 Setup & Run  
1. Install dependencies (e.g., `streamlit`, `pandas`).  
    ```bash  
    pip install streamlit pandas  
    ```  
2. Run the app:  
    ```bash  
    streamlit run Pannya_Quorum_Trap_v5_safe.py  
    ```  
3. Use the sidebar to upload or create a profile, add sources, indicators and metadata, then use the Seal & Export panel to generate your JSON bundle for archival or sharing.

---

 📂 Repository Structure
