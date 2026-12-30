<div align="center">

# 🚆 ProcureAI
### ✨ Autonomous Rolling-Stock Procurement & Vendor Intelligence Platform

[![IIT Kharagpur](https://img.shields.io/badge/IIT%20Kharagpur-Kshitij%202027-00F0FF?style=for-the-badge)](https://ktj.in)
[![Challenge](https://img.shields.io/badge/TechTriad-Texmaco%20Rail-7B61FF?style=for-the-badge)](#)
[![Built With](https://img.shields.io/badge/Python-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Status](https://img.shields.io/badge/Status-Live%20Prototype%20Structure-00E676?style=for-the-badge)](#)

*Transforming manual, fragmented rolling-stock procurement into an explainable, auditable, and AI-assisted decision workflow.*

</div>

---

## 🎯 Problem Statement

Rolling-stock manufacturing (bogie assemblies, couplers, structural steel) involves high-value, specification-heavy procurements. In traditional workflows, procurement teams struggle with:

- **📄 Fragmented Vendor Quotes:** Quotations arrive in inconsistent PDF, Excel, and CSV formats.
- **💸 Manual Landed Cost Errors:** Comparing base prices without standardizing GST, freight, and delivery timelines leads to misleading L1 selections.
- **⚠️ Hidden Technical Deviations & Missing Data:** Non-compliant bids or missing commercial fields (such as GST or freight) slip through manual reviews.
- **🔒 Lack of Explainability & Auditability:** Decisions often lack documented justifications, making compliance audits difficult.

---

## 💡 How ProcureAI Solves It

ProcureAI unifies the entire procurement lifecycle into **5 structured, glassmorphic modules**:

1. **📝 Standardized Intake** — Converts raw material requisitions into structured, editable RFQs.
2. **🔍 Automated Extraction & Gap Detection** — Parses PDF, Excel, and CSV quotes and flags missing commercial fields or technical deviations instantly.
3. **🧮 True Landed Cost Normalization** — Computes exact Total Landed Cost (`Base Price × (1 + GST%) + Freight`) across all vendors for an apples-to-apples comparison.
4. **🤖 Explainable AI Advisory (ProcureBot)** — Replaces blind "lowest price" picks with dynamic weighted scoring (`Cost`, `Delivery Speed`, `Quality`, `Reliability`), Good vs. Bad pros/cons cards, and interactive Q&A.
5. **✅ Human-in-the-Loop Governance** — Never issues blind auto-POs. Every override and final award requires mandatory manager justification logged directly into an audit trail.

---

## ⚡ Key Features Implemented (Current Prototype Structure)

- **🌌 Futuristic Splash Screen & Access Gate:** 3D metallic hexagonal logo with glassmorphism, pulsing lighting animations, and role-based portal selection (*Lead Procurement Officer*, *Senior Manager*, *Technical Auditor*).
- **📊 Module 1 — Command Dashboard:** Live KPI cards tracking Requisitions, RFQs Issued, Quotations, and Flagged Data Gaps; interactive bar charts comparing Explainable Score (/100) vs. Total Landed Cost (₹ Lakh); and a real-time System Audit Trail table.
- **📝 Module 2 — Material Requisition & Editable RFQ:** Create new rolling-stock requisitions with item name, quantity, unit, and technical specification, then auto-draft and edit standardized vendor RFQ templates.
- **📄 Module 3 — PDF / Excel Quotation Extractor:** Upload vendor quotes in PDF, XLSX, or CSV format (`pdfplumber` + `openpyxl`). Automatically extracts pricing, tax, freight, lead time, quality, and reliability scores while flagging missing fields and non-compliant keywords.
- **📋 Module 4 — Comparative Statement Matrix:** Side-by-side normalized commercial and technical matrix displaying calculated Total Landed Cost (₹ Lakh) with one-click CSV export.
- **🤖 Module 5 — ProcureBot (AI Advisor & Human Approval):** Dynamic weight sliders (*Cost, Delivery Speed, Quality, Reliability*), interactive Q&A advisor (*"Who is cheapest?"*, *"Fastest delivery?"*, *"Show risks"*), Good vs. Bad visual pros/cons cards for every vendor, and manual override with mandatory manager justification logging.

---

## 🗺️ Roadmap: Features to Add in the 36-Hour Finale

| Pillar | Planned Enhancement |
| :--- | :--- |
| **🚀 Cinematic Launching & UI Polish** | High-frame-rate animated launch transition, smoother inter-module animations, and responsive layouts across devices. |
| **🔐 Security & Access Control** | Proper role-based authentication with hashed credentials, session timeouts, and protected manager approval gates. |
| **💾 Persistent Record Book** | Database-backed storage (SQLite / PostgreSQL) so all requisitions, quotes, and approvals persist across sessions. |
| **🧠 Dual-Mode ProcureBot AI** | **Offline Mode** (deterministic rule-based engine for zero-internet reliability) + **Online Mode** (LLM-powered deep vendor synthesis and negotiation insights). |
| **📂 File Saving & Batch Workflows** | Multi-file PDF/Excel batch uploads, auto-drafted vendor clarification emails, and downloadable formatted PDF comparative statements. |
| **🛡️ Hardened Audit Logging** | Tamper-evident timestamped logs capturing every edit, slider change, override, and final decision. |

---

## 🛠️ Tech Stack

- **🎨 Frontend & Framework:** Python, Streamlit, Custom CSS3 (Glassmorphism, 3D SVG, Keyframe Animations)
- **📈 Data & Analytics:** Pandas, NumPy
- **📑 Document Parsing:** `pdfplumber`, `openpyxl`

---

## 🚀 Run Locally

```bash
git clone [https://github.com/kishlayanand-tech/ProcureAI-KTJ27.git](https://github.com/kishlayanand-tech/ProcureAI-KTJ27.git)
cd ProcureAI-KTJ27
pip install -r requirements.txt
streamlit run app.py
