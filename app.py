import re
from datetime import date, datetime
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="ProcureAI | IIT KGP Kshitij '27",
    page_icon="🚆",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ==========================================
# FUTURISTIC 3D CSS & ANIMATIONS
# ==========================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Inter:wght@300;400;600;700&display=swap');

.stApp {
    background: radial-gradient(circle at 20% 20%, #0f1c30 0%, #070b14 55%, #04060b 100%);
    color: #e6f1ff;
    font-family: 'Inter', sans-serif;
}

#MainMenu, footer, header { visibility: hidden; }

@keyframes fadeSlideUp {
    0% { opacity: 0; transform: translateY(22px) scale(0.98); }
    100% { opacity: 1; transform: translateY(0) scale(1); }
}

@keyframes float3D {
    0%, 100% { transform: perspective(900px) rotateY(-8deg) rotateX(6deg) translateY(0px); }
    50% { transform: perspective(900px) rotateY(8deg) rotateX(-4deg) translateY(-10px); }
}

@keyframes corePulse {
    0%, 100% { filter: drop-shadow(0 18px 30px rgba(0, 0, 0, 0.85)) drop-shadow(0 0 22px rgba(0, 240, 255, 0.55)); }
    50% { filter: drop-shadow(0 28px 40px rgba(0, 0, 0, 0.9)) drop-shadow(0 0 42px rgba(123, 97, 255, 0.85)); }
}

@keyframes shimmer {
    0% { background-position: -200% center; }
    100% { background-position: 200% center; }
}

@keyframes botHover {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-6px); }
}

.module-animate {
    animation: fadeSlideUp 0.45s cubic-bezier(0.22, 1, 0.36, 1) forwards;
}

.logo-3d-wrap {
    display: flex;
    justify-content: center;
    margin: 0.5rem auto 1rem auto;
    animation: float3D 5s ease-in-out infinite, corePulse 3.5s ease-in-out infinite;
}

.brand-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 3.8rem;
    font-weight: 900;
    letter-spacing: 5px;
    background: linear-gradient(90deg, #00f0ff, #ffffff, #7b61ff, #00f0ff);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shimmer 4s linear infinite;
    text-align: center;
    margin-bottom: 0.2rem;
}

.brand-subtitle {
    text-align: center;
    color: #8ea4c8;
    font-size: 1.05rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 2rem;
}

.badge-ktj {
    display: inline-block;
    padding: 6px 18px;
    border-radius: 999px;
    background: rgba(0, 240, 255, 0.1);
    border: 1px solid rgba(0, 240, 255, 0.45);
    color: #00f0ff;
    font-family: 'Orbitron', sans-serif;
    font-size: 0.78rem;
    letter-spacing: 2px;
    margin-bottom: 1rem;
}

.glass-card {
    background: rgba(15, 25, 45, 0.65);
    border: 1px solid rgba(0, 240, 255, 0.22);
    border-radius: 18px;
    padding: 22px 24px;
    backdrop-filter: blur(14px);
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.45);
    transition: all 0.28s ease;
    margin-bottom: 12px;
}

.glass-card:hover {
    transform: translateY(-4px);
    border-color: rgba(0, 240, 255, 0.75);
    box-shadow: 0 16px 40px rgba(0, 240, 255, 0.15);
}

.bot-card {
    background: linear-gradient(145deg, rgba(10, 28, 52, 0.92), rgba(20, 14, 48, 0.92));
    border: 1px solid rgba(0, 240, 255, 0.5);
    border-radius: 20px;
    padding: 20px 24px;
    box-shadow: 0 0 30px rgba(0, 240, 255, 0.15);
    margin-bottom: 16px;
}

.bot-avatar-wrap {
    animation: botHover 3s ease-in-out infinite;
    display: flex;
    justify-content: center;
    align-items: center;
}

.pro-pill {
    display: inline-block;
    background: rgba(0, 230, 118, 0.15);
    border: 1px solid rgba(0, 230, 118, 0.5);
    color: #69f0ae;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.78rem;
    margin: 2px 4px 2px 0;
}

.con-pill {
    display: inline-block;
    background: rgba(255, 77, 141, 0.15);
    border: 1px solid rgba(255, 77, 141, 0.5);
    color: #ff80ab;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.78rem;
    margin: 2px 4px 2px 0;
}

.feature-icon { font-size: 2.1rem; margin-bottom: 8px; }
.feature-name { font-family: 'Orbitron', sans-serif; font-size: 1.05rem; font-weight: 700; color: #f0f7ff; margin-bottom: 4px; }
.feature-desc { font-size: 0.86rem; color: #9bb1d4; line-height: 1.4; }

.stButton > button {
    width: 100%;
    border-radius: 12px;
    border: 1px solid rgba(0, 240, 255, 0.5);
    background: linear-gradient(135deg, rgba(0, 240, 255, 0.16), rgba(123, 97, 255, 0.2));
    color: #e8f8ff;
    font-family: 'Orbitron', sans-serif;
    font-weight: 600;
    letter-spacing: 1px;
    padding: 0.65rem 1.2rem;
    transition: all 0.25s ease;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #00f0ff, #7b61ff);
    color: #04070d;
    border-color: #00f0ff;
    box-shadow: 0 0 22px rgba(0, 240, 255, 0.55);
    transform: translateY(-2px);
}

.kpi-box {
    background: rgba(12, 22, 42, 0.75);
    border: 1px solid rgba(0, 240, 255, 0.25);
    border-radius: 14px;
    padding: 18px;
    text-align: center;
}
.kpi-val { font-family: 'Orbitron', sans-serif; font-size: 2rem; font-weight: 700; color: #00f0ff; }
.kpi-lbl { font-size: 0.8rem; color: #8ea4c8; letter-spacing: 1px; text-transform: uppercase; }
</style>
""", unsafe_allow_html=True)

# ==========================================
# REALISTIC 3D METALLIC LOGO & ROBOT AVATAR
# ==========================================
LOGO_3D_SVG = """
<div class="logo-3d-wrap">
<svg width="165" height="165" viewBox="0 0 200 200" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- 3D Outer Chrome Rim -->
    <linearGradient id="chromeRim" x1="20" y1="10" x2="180" y2="190" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#E6F8FF"/>
      <stop offset="28%" stop-color="#00E5FF"/>
      <stop offset="60%" stop-color="#183254"/>
      <stop offset="100%" stop-color="#7B61FF"/>
    </linearGradient>
    <!-- Extruded 3D Side Shadow -->
    <linearGradient id="bevelSide" x1="0" y1="0" x2="0" y2="200" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#0A1A30"/>
      <stop offset="100%" stop-color="#02050B"/>
    </linearGradient>
    <!-- Inner Glass Sphere -->
    <radialGradient id="coreGlow" cx="50%" cy="38%" r="60%">
      <stop offset="0%" stop-color="#1D4E7A"/>
      <stop offset="65%" stop-color="#091529"/>
      <stop offset="100%" stop-color="#030710"/>
    </radialGradient>
    <!-- 3D P Emblem Gradient -->
    <linearGradient id="pMetal" x1="65" y1="52" x2="140" y2="148" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="35%" stop-color="#00F0FF"/>
      <stop offset="100%" stop-color="#7B61FF"/>
    </linearGradient>
    <!-- Glossy Glass Highlight -->
    <linearGradient id="glassShine" x1="100" y1="20" x2="100" y2="95" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.0"/>
    </linearGradient>
  </defs>
  <!-- 3D Drop Base (Thickness Layer) -->
  <polygon points="100,16 178,61 178,151 100,196 22,151 22,61" fill="url(#bevelSide)"/>
  <!-- Main Beveled Hexagon -->
  <polygon points="100,8 178,53 178,143 100,188 22,143 22,53" stroke="url(#chromeRim)" stroke-width="6" fill="url(#coreGlow)"/>
  <!-- Recessed Inner Metallic Ring -->
  <polygon points="100,26 160,61 160,131 100,166 40,131 40,61" stroke="rgba(0,240,255,0.45)" stroke-width="2" fill="rgba(4,12,26,0.65)"/>
  <!-- Orbiting Tech Arcs -->
  <circle cx="100" cy="96" r="56" stroke="rgba(0,240,255,0.28)" stroke-width="1.5" stroke-dasharray="10 6"/>
  <circle cx="100" cy="96" r="46" stroke="rgba(123,97,255,0.5)" stroke-width="2" stroke-dasharray="32 18"/>
  <!-- 3D Extruded "P" Shadow -->
  <path d="M74 134V66H112C127 66 138 75 138 90C138 105 127 114 112 114H91V134H74ZM91 98H110C116 98 121 95 121 90C121 85 116 82 110 82H91V98Z" fill="#02050C" transform="translate(4,6)"/>
  <!-- Main 3D Metallic "P" -->
  <path d="M74 134V66H112C127 66 138 75 138 90C138 105 127 114 112 114H91V134H74ZM91 98H110C116 98 121 95 121 90C121 85 116 82 110 82H91V98Z" fill="url(#pMetal)"/>
  <!-- Glowing AI Node Dot -->
  <circle cx="132" cy="128" r="9" fill="#00F0FF"/>
  <circle cx="129" cy="125" r="3" fill="#FFFFFF"/>
  <!-- Top Glass Reflection -->
  <polygon points="100,14 172,55 100,96 28,55" fill="url(#glassShine)"/>
</svg>
</div>
"""

ROBOT_SVG = """
<div class="bot-avatar-wrap">
<svg width="95" height="95" viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="botShell" x1="20" y1="20" x2="100" y2="100" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#E0F7FA"/>
      <stop offset="50%" stop-color="#284B70"/>
      <stop offset="100%" stop-color="#0D1B2A"/>
    </linearGradient>
    <radialGradient id="eyeGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="45%" stop-color="#00F0FF"/>
      <stop offset="100%" stop-color="#0066FF" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <!-- Antenna -->
  <line x1="60" y1="14" x2="60" y2="28" stroke="#00F0FF" stroke-width="3"/>
  <circle cx="60" cy="11" r="5" fill="#00F0FF"/>
  <!-- Head Shell -->
  <rect x="22" y="28" width="76" height="58" rx="20" fill="url(#botShell)" stroke="#00F0FF" stroke-width="2.5"/>
  <!-- Side Ears -->
  <rect x="12" y="46" width="10" height="22" rx="5" fill="#00F0FF"/>
  <rect x="98" y="46" width="10" height="22" rx="5" fill="#7B61FF"/>
  <!-- Visor Screen -->
  <rect x="30" y="39" width="60" height="32" rx="10" fill="#040A14" stroke="rgba(0,240,255,0.5)" stroke-width="1.5"/>
  <!-- Glowing Eyes -->
  <circle cx="46" cy="55" r="8" fill="url(#eyeGlow)"/>
  <circle cx="74" cy="55" r="8" fill="url(#eyeGlow)"/>
  <!-- Voice Wave Mouth -->
  <rect x="46" y="77" width="28" height="3" rx="1.5" fill="#00F0FF"/>
  <!-- Base Collar -->
  <rect x="42" y="90" width="36" height="10" rx="5" fill="#1B324D" stroke="#00F0FF" stroke-width="1.5"/>
</svg>
</div>
"""

# ==========================================
# CORE DATA & LOGIC
# ==========================================
REQUIRED_FIELDS = [
    "vendor_name",
    "item_name",
    "base_price_lakh",
    "tax_pct",
    "freight_lakh",
    "lead_time_days",
    "quality_score",
    "reliability_score",
]


def get_sample_requisitions():
    return [
        {
            "req_id": "REQ-2027-001",
            "item_name": "Bogie assemblies",
            "quantity": 200,
            "unit": "nos.",
            "required_date": "2027-03-15",
            "specification": "IS/IRS standard cast steel bogie, 25T load",
            "category": "Fabricated Assemblies",
        },
        {
            "req_id": "REQ-2027-002",
            "item_name": "Couplers",
            "quantity": 200,
            "unit": "nos.",
            "required_date": "2027-03-20",
            "specification": "High-tensile CBC coupler Grade E steel",
            "category": "Specialised Engineering",
        },
        {
            "req_id": "REQ-2027-003",
            "item_name": "Steel plates",
            "quantity": 500,
            "unit": "MT",
            "required_date": "2027-02-28",
            "specification": "IS 2062 E250/E350 structural steel plate",
            "category": "Raw Materials",
        },
    ]


def get_sample_quotations():
    return pd.DataFrame([
        {
            "vendor_name": "Vendor A (Bharat Rail)",
            "item_name": "Bogie assemblies",
            "base_price_lakh": 8.40,
            "tax_pct": 18.0,
            "freight_lakh": 0.09,
            "lead_time_days": 30,
            "quality_score": 85.0,
            "reliability_score": 90.0,
            "technical_compliant": True,
            "technical_notes": "Meets 25T spec.",
            "source_file": "vendor_a.pdf",
            "confidence": "High (96%)",
        },
        {
            "vendor_name": "Vendor B (Kalinga Heavy)",
            "item_name": "Bogie assemblies",
            "base_price_lakh": 8.65,
            "tax_pct": 18.0,
            "freight_lakh": 0.09,
            "lead_time_days": 20,
            "quality_score": 98.0,
            "reliability_score": 98.0,
            "technical_compliant": True,
            "technical_notes": "Full RDSO compliance.",
            "source_file": "vendor_b.pdf",
            "confidence": "High (98%)",
        },
        {
            "vendor_name": "Vendor C (Eastern Steel)",
            "item_name": "Bogie assemblies",
            "base_price_lakh": 8.20,
            "tax_pct": 18.0,
            "freight_lakh": 0.12,
            "lead_time_days": 45,
            "quality_score": 78.0,
            "reliability_score": 75.0,
            "technical_compliant": True,
            "technical_notes": "Longer lead time.",
            "source_file": "vendor_c.xlsx",
            "confidence": "High (94%)",
        },
        {
            "vendor_name": "Vendor D (Metro Castings)",
            "item_name": "Bogie assemblies",
            "base_price_lakh": 7.90,
            "tax_pct": 18.0,
            "freight_lakh": 0.10,
            "lead_time_days": 35,
            "quality_score": 68.0,
            "reliability_score": 70.0,
            "technical_compliant": False,
            "technical_notes": "DEVIATION: 20T offered instead of 25T.",
            "source_file": "vendor_d.pdf",
            "confidence": "Medium (82%)",
        },
        {
            "vendor_name": "Vendor E (Apex Foundry)",
            "item_name": "Bogie assemblies",
            "base_price_lakh": 8.50,
            "tax_pct": np.nan,
            "freight_lakh": np.nan,
            "lead_time_days": 28,
            "quality_score": 82.0,
            "reliability_score": np.nan,
            "technical_compliant": True,
            "technical_notes": "GST & freight missing.",
            "source_file": "vendor_e.pdf",
            "confidence": "Low (Review)",
        },
    ])


def flag_missing_fields(df):
    flags = []
    for idx, row in df.iterrows():
        missing = [c for c in REQUIRED_FIELDS if pd.isna(row.get(c))]
        if missing:
            flags.append({"vendor_name": row.get("vendor_name", f"Row {idx + 1}"), "missing_fields": missing})
    return flags


def extract_from_pdf(uploaded_file):
    try:
        import pdfplumber
    except ImportError:
        st.error("pdfplumber is not installed. Run: py -m pip install pdfplumber")
        return pd.DataFrame()

    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            t = page.extract_text()
            if t:
                text += t + "\n"

    def num(pattern):
        m = re.search(pattern, text, re.IGNORECASE)
        return float(m.group(1).replace(",", "")) if m else np.nan

    vendor = re.search(r"Vendor\s*[:\-]\s*(.+)", text, re.IGNORECASE)
    item = re.search(r"Item\s*[:\-]\s*(.+)", text, re.IGNORECASE)
    non_comp = bool(re.search(r"non[\-\s]?compliant|deviation|rejected", text, re.IGNORECASE))

    row = {
        "vendor_name": vendor.group(1).strip() if vendor else f"Unknown ({uploaded_file.name})",
        "item_name": item.group(1).strip() if item else None,
        "base_price_lakh": num(r"(?:Base\s*Price|Unit\s*Price|Price)\s*(?:\(INR\s*lakh\))?\s*[:\-]\s*([\d.,]+)"),
        "tax_pct": num(r"(?:GST|Tax)\s*(?:%|pct)?\s*[:\-]\s*([\d.,]+)"),
        "freight_lakh": num(r"Freight\s*(?:\(INR\s*lakh\))?\s*[:\-]\s*([\d.,]+)"),
        "lead_time_days": num(r"Lead\s*Time\s*(?:\(days\))?\s*[:\-]\s*([\d.,]+)"),
        "quality_score": num(r"Quality\s*(?:Score)?\s*(?:%)?\s*[:\-]\s*([\d.,]+)"),
        "reliability_score": num(r"Reliability\s*(?:Score)?\s*(?:%)?\s*[:\-]\s*([\d.,]+)"),
        "technical_compliant": not non_comp,
        "technical_notes": "Deviation detected." if non_comp else "Extracted from PDF.",
        "source_file": uploaded_file.name,
    }
    miss = sum(1 for k in REQUIRED_FIELDS if pd.isna(row[k]))
    row["confidence"] = "High (95%)" if miss == 0 else f"Low ({miss} fields missing)"
    return pd.DataFrame([row])


def extract_from_excel(uploaded_file):
    df = pd.read_csv(uploaded_file) if uploaded_file.name.lower().endswith(".csv") else pd.read_excel(uploaded_file)
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    for c in REQUIRED_FIELDS + ["technical_compliant", "technical_notes"]:
        if c not in df.columns:
            df[c] = np.nan
    df["source_file"] = uploaded_file.name
    df["confidence"] = df.apply(
        lambda r: "Low (Missing Fields)" if any(pd.isna(r[c]) for c in REQUIRED_FIELDS) else "High (95%)",
        axis=1,
    )
    return df


def compute_landed_cost(df):
    out = df.copy()
    for c in ["base_price_lakh", "tax_pct", "freight_lakh", "lead_time_days", "quality_score", "reliability_score"]:
        out[c] = pd.to_numeric(out[c], errors="coerce")
    out["landed_cost_lakh"] = np.where(
        out["base_price_lakh"].notna() & out["tax_pct"].notna() & out["freight_lakh"].notna(),
        np.round(out["base_price_lakh"] * (1 + out["tax_pct"] / 100.0) + out["freight_lakh"], 2),
        np.nan,
    )
    return out


def rank_vendors(df, w_cost=0.40, w_delivery=0.25, w_quality=0.20, w_reliability=0.15, overrides=None):
    overrides = overrides or []
    s = compute_landed_cost(df)
    total_w = w_cost + w_delivery + w_quality + w_reliability
    if total_w <= 0:
        w_cost, w_delivery, w_quality, w_reliability = 0.40, 0.25, 0.20, 0.15
    else:
        w_cost, w_delivery, w_quality, w_reliability = (
            w_cost / total_w,
            w_delivery / total_w,
            w_quality / total_w,
            w_reliability / total_w,
        )

    s["is_eligible"] = (
        (s["technical_compliant"].fillna(False) | s["vendor_name"].isin(overrides))
        & s["landed_cost_lakh"].notna()
        & s["lead_time_days"].notna()
        & s["quality_score"].notna()
        & s["reliability_score"].notna()
    )
    s["final_score"] = np.nan
    s["reason"] = ""

    elig = s[s["is_eligible"]]
    if not elig.empty:
        min_c, min_l = elig["landed_cost_lakh"].min(), elig["lead_time_days"].min()
        for i, r in s.iterrows():
            if r["is_eligible"]:
                score = (
                    w_cost * (min_c / r["landed_cost_lakh"] * 100)
                    + w_delivery * (min_l / r["lead_time_days"] * 100)
                    + w_quality * r["quality_score"]
                    + w_reliability * r["reliability_score"]
                )
                s.at[i, "final_score"] = round(score, 1)
                notes = []
                if r["landed_cost_lakh"] == min_c:
                    notes.append("lowest cost")
                if r["lead_time_days"] == min_l:
                    notes.append("fastest delivery")
                if r["quality_score"] >= 90:
                    notes.append("high quality")
                if r["reliability_score"] >= 90:
                    notes.append("strong reliability")
                s.at[i, "reason"] = "Eligible (" + (", ".join(notes) if notes else "balanced") + ")."
            else:
                s.at[i, "reason"] = "Excluded: Non-compliant." if not r["technical_compliant"] else "Excluded: Missing fields."
    return s.sort_values(by=["is_eligible", "final_score"], ascending=[False, False], na_position="last").reset_index(drop=True)


def get_pros_cons(row, min_c, min_l):
    pros, cons = [], []
    if not row["is_eligible"]:
        if not row["technical_compliant"]:
            cons.append(f"Technical Deviation: {row['technical_notes']}")
        if pd.isna(row["landed_cost_lakh"]):
            cons.append("Missing commercial data (GST / Freight)")
        if pd.isna(row["reliability_score"]):
            cons.append("Reliability score unavailable")
        return pros, cons

    if row["landed_cost_lakh"] == min_c:
        pros.append(f"Lowest landed cost (₹{row['landed_cost_lakh']:.2f} L)")
    else:
        diff = row["landed_cost_lakh"] - min_c
        cons.append(f"₹{diff:.2f} L costlier than L1")

    if row["lead_time_days"] == min_l:
        pros.append(f"Fastest delivery ({int(row['lead_time_days'])} days)")
    else:
        delay = int(row["lead_time_days"] - min_l)
        cons.append(f"{delay} days slower than fastest")

    if row["quality_score"] >= 90:
        pros.append(f"Top-tier quality ({row['quality_score']:.0f}/100)")
    elif row["quality_score"] < 80:
        cons.append(f"Below-average quality ({row['quality_score']:.0f}/100)")

    if row["reliability_score"] >= 90:
        pros.append(f"High reliability ({row['reliability_score']:.0f}/100)")
    elif row["reliability_score"] < 80:
        cons.append(f"Delivery risk ({row['reliability_score']:.0f}/100)")

    return pros, cons


def advisor_bot_reply(question, ranked_df):
    q = question.lower()
    elig = ranked_df[ranked_df["is_eligible"]]
    if elig.empty:
        return "⚠️ No eligible vendors available yet. Please complete missing commercial fields or review technical compliance."

    top = elig.iloc[0]
    cheapest = elig.sort_values("landed_cost_lakh").iloc[0]
    fastest = elig.sort_values("lead_time_days").iloc[0]
    non_elig = ranked_df[~ranked_df["is_eligible"]]

    if any(k in q for k in ["cheap", "lowest", "cost", "price", "money", "save"]):
        return (
            f"💰 **Cost Analysis:** **{cheapest['vendor_name']}** has the lowest landed cost at "
            f"**₹{cheapest['landed_cost_lakh']:.2f} Lakh/unit**. However, compare its lead time "
            f"(**{int(cheapest['lead_time_days'])} days**) and quality (**{cheapest['quality_score']:.0f}/100**) "
            f"before awarding. If you want balanced value, **{top['vendor_name']}** still leads overall at **{top['final_score']}/100**."
        )
    elif any(k in q for k in ["fast", "quick", "time", "delivery", "urgent"]):
        return (
            f"⚡ **Delivery Analysis:** **{fastest['vendor_name']}** delivers fastest in **{int(fastest['lead_time_days'])} days** "
            f"with a quality score of **{fastest['quality_score']:.0f}/100** and landed cost of **₹{fastest['landed_cost_lakh']:.2f} Lakh**."
        )
    elif any(k in q for k in ["risk", "bad", "reject", "exclude", "missing", "deviation", "warning"]):
        if non_elig.empty:
            return "✅ Zero excluded vendors! All active quotes are technically compliant and complete."
        lines = [f"- **{r['vendor_name']}**: {r['reason']} ({r['technical_notes']})" for _, r in non_elig.iterrows()]
        return "🚨 **Risk & Exclusion Report:**\n" + "\n".join(lines)
    else:
        return (
            f"🤖 **ProcureBot Logical Verdict:** Based on your current weight priorities, **{top['vendor_name']}** "
            f"is the strongest choice (**{top['final_score']}/100**). It offers **₹{top['landed_cost_lakh']:.2f} Lakh** landed cost, "
            f"**{int(top['lead_time_days'])} days** delivery, and **{top['quality_score']:.0f}/100** quality. "
            f"While **{cheapest['vendor_name']}** is cheaper, **{top['vendor_name']}** wins on overall risk-adjusted value."
        )


# ==========================================
# SESSION STATE
# ==========================================
if "stage" not in st.session_state:
    st.session_state.stage = "splash"
if "active_module" not in st.session_state:
    st.session_state.active_module = "hub"
if "user_name" not in st.session_state:
    st.session_state.user_name = "Officer"
if "user_role" not in st.session_state:
    st.session_state.user_role = "Lead Procurement Officer"
if "reqs" not in st.session_state:
    st.session_state.reqs = get_sample_requisitions()
if "rfqs" not in st.session_state:
    st.session_state.rfqs = []
if "quotes" not in st.session_state:
    st.session_state.quotes = get_sample_quotations()
if "audit" not in st.session_state:
    st.session_state.audit = [{"time": datetime.now().strftime("%H:%M"), "role": "System", "action": "ProcureAI engine initialized."}]
if "overrides" not in st.session_state:
    st.session_state.overrides = []
if "bot_history" not in st.session_state:
    st.session_state.bot_history = []

# ==========================================
# STAGE 1: SPLASH SCREEN
# ==========================================
if st.session_state.stage == "splash":
    st.markdown('<div class="module-animate" style="padding-top: 6vh; text-align:center;">', unsafe_allow_html=True)
    st.markdown('<span class="badge-ktj">IIT KHARAGPUR • KSHITIJ 2027 • TECHTRIAD</span>', unsafe_allow_html=True)
    st.markdown(LOGO_3D_SVG, unsafe_allow_html=True)
    st.markdown('<div class="brand-title">PROCURE AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="brand-subtitle">Autonomous Rolling-Stock Procurement &amp; Vendor Intelligence</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns([1.2, 1, 1.2])
    with c2:
        if st.button("⚡ LAUNCH SYSTEM"):
            st.session_state.stage = "login"
            st.rerun()

# ==========================================
# STAGE 2: LOGIN GATE
# ==========================================
elif st.session_state.stage == "login":
    st.markdown('<div class="module-animate" style="padding-top: 4vh; text-align:center;">', unsafe_allow_html=True)
    st.markdown(LOGO_3D_SVG, unsafe_allow_html=True)
    st.markdown('<div class="brand-title" style="font-size:2.4rem;">ACCESS GATE</div>', unsafe_allow_html=True)
    st.markdown('<div class="brand-subtitle">Texmaco Rail Command Portal</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns([1.1, 1.2, 1.1])
    with c2:
        st.markdown('<div class="glass-card module-animate">', unsafe_allow_html=True)
        uname = st.text_input("Operator ID / Name", value="Kishlay Anand")
        role = st.selectbox("Clearance Role", ["Lead Procurement Officer", "Senior Manager", "Technical Auditor"])
        pin = st.text_input("Passcode", type="password", value="2027")
        if st.button("🔓 AUTHENTICATE & ENTER"):
            st.session_state.user_name = uname or "Officer"
            st.session_state.user_role = role
            st.session_state.audit.append({
                "time": datetime.now().strftime("%H:%M"),
                "role": role,
                "action": f"{st.session_state.user_name} logged in.",
            })
            st.session_state.stage = "app"
            st.session_state.active_module = "hub"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

# ==========================================
# STAGE 3: MAIN APPLICATION
# ==========================================
else:
    top1, top2, top3 = st.columns([3, 1.2, 1])
    with top1:
        st.markdown(
            f'<div style="font-family:Orbitron,sans-serif; font-size:1.35rem; color:#00f0ff;">'
            f'🚆 PROCURE AI <span style="font-size:0.75rem; color:#8ea4c8;">| {st.session_state.user_name} ({st.session_state.user_role})</span></div>',
            unsafe_allow_html=True,
        )
    with top2:
        if st.session_state.active_module != "hub":
            if st.button("⬅ COMMAND HUB"):
                st.session_state.active_module = "hub"
                st.rerun()
    with top3:
        if st.button("🔒 LOCK"):
            st.session_state.stage = "splash"
            st.rerun()

    st.markdown("<hr style='border-color:rgba(0,240,255,0.2); margin:8px 0 22px 0;'>", unsafe_allow_html=True)

    # ---------- HUB ----------
    if st.session_state.active_module == "hub":
        st.markdown('<div class="module-animate">', unsafe_allow_html=True)
        st.markdown("### Select a Module to Launch")
        st.caption("Each engine runs inside an isolated glass workspace with live audit logging.")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(
                '<div class="glass-card" style="border-top:3px solid #00f0ff;">'
                '<div class="feature-icon">📊</div>'
                '<div class="feature-name">1. Command Dashboard</div>'
                '<div class="feature-desc">Live KPIs, landed cost vs score analytics, and tamper-evident audit logs.</div>'
                '</div>',
                unsafe_allow_html=True,
            )
            if st.button("OPEN DASHBOARD", key="btn_dash"):
                st.session_state.active_module = "dash"
                st.rerun()

        with col2:
            st.markdown(
                '<div class="glass-card" style="border-top:3px solid #7b61ff;">'
                '<div class="feature-icon">📝</div>'
                '<div class="feature-name">2. Requisition & RFQ</div>'
                '<div class="feature-desc">Create rolling-stock requisitions and auto-draft editable vendor RFQs.</div>'
                '</div>',
                unsafe_allow_html=True,
            )
            if st.button("OPEN REQUISITIONS", key="btn_req"):
                st.session_state.active_module = "req"
                st.rerun()

        with col3:
            st.markdown(
                '<div class="glass-card" style="border-top:3px solid #ff4d8d;">'
                '<div class="feature-icon">📄</div>'
                '<div class="feature-name">3. Quote Extractor</div>'
                '<div class="feature-desc">Parse vendor PDF/Excel quotes and auto-flag missing commercial fields.</div>'
                '</div>',
                unsafe_allow_html=True,
            )
            if st.button("OPEN EXTRACTOR", key="btn_ext"):
                st.session_state.active_module = "ext"
                st.rerun()

        col4, col5 = st.columns(2)
        with col4:
            st.markdown(
                '<div class="glass-card" style="border-top:3px solid #00e676;">'
                '<div class="feature-icon">📋</div>'
                '<div class="feature-name">4. Comparative Statement</div>'
                '<div class="feature-desc">Side-by-side technical & commercial matrix with landed cost math.</div>'
                '</div>',
                unsafe_allow_html=True,
            )
            if st.button("OPEN MATRIX", key="btn_mat"):
                st.session_state.active_module = "mat"
                st.rerun()

        with col5:
            st.markdown(
                '<div class="glass-card" style="border-top:3px solid #ffbe0b;">'
                '<div class="feature-icon">🤖</div>'
                '<div class="feature-name">5. AI Advisor Robot</div>'
                '<div class="feature-desc">Interactive AI bot comparing Good vs Bad pros/cons with logical verdicts.</div>'
                '</div>',
                unsafe_allow_html=True,
            )
            if st.button("LAUNCH AI ADVISOR", key="btn_rank"):
                st.session_state.active_module = "rank"
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    # ---------- MODULE 1: DASHBOARD ----------
    elif st.session_state.active_module == "dash":
        st.markdown('<div class="module-animate">', unsafe_allow_html=True)
        st.markdown("## 📊 Command Dashboard")
        ranked = rank_vendors(st.session_state.quotes, overrides=st.session_state.overrides)
        k1, k2, k3, k4 = st.columns(4)
        k1.markdown(f'<div class="kpi-box"><div class="kpi-val">{len(st.session_state.reqs)}</div><div class="kpi-lbl">Requisitions</div></div>', unsafe_allow_html=True)
        k2.markdown(f'<div class="kpi-box"><div class="kpi-val">{len(st.session_state.rfqs)}</div><div class="kpi-lbl">RFQs Issued</div></div>', unsafe_allow_html=True)
        k3.markdown(f'<div class="kpi-box"><div class="kpi-val">{len(st.session_state.quotes)}</div><div class="kpi-lbl">Quotations</div></div>', unsafe_allow_html=True)
        k4.markdown(f'<div class="kpi-box"><div class="kpi-val" style="color:#ff4d8d;">{len(flag_missing_fields(st.session_state.quotes))}</div><div class="kpi-lbl">Flagged Gaps</div></div>', unsafe_allow_html=True)

        st.markdown("")
        elig = ranked[ranked["is_eligible"]]
        if not elig.empty:
            ca, cb = st.columns(2)
            with ca:
                st.markdown('<div class="glass-card"><b>Explainable Score (/100)</b></div>', unsafe_allow_html=True)
                st.bar_chart(elig.set_index("vendor_name")["final_score"])
            with cb:
                st.markdown('<div class="glass-card"><b>Total Landed Cost (₹ Lakh)</b></div>', unsafe_allow_html=True)
                st.bar_chart(elig.set_index("vendor_name")["landed_cost_lakh"])

        st.subheader("System Audit Trail")
        st.dataframe(pd.DataFrame(st.session_state.audit), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ---------- MODULE 2: REQUISITION & RFQ ----------
    elif st.session_state.active_module == "req":
        st.markdown('<div class="module-animate">', unsafe_allow_html=True)
        st.markdown("## 📝 Material Requisition & Editable RFQ")
        with st.expander("➕ Create New Material Requisition"):
            with st.form("req_form"):
                name = st.text_input("Item Name")
                qty = st.number_input("Quantity", min_value=1, value=100)
                unit = st.selectbox("Unit", ["nos.", "MT", "sets"])
                spec = st.text_area("Specification")
                if st.form_submit_button("Save Requisition"):
                    st.session_state.reqs.append({
                        "req_id": f"REQ-{len(st.session_state.reqs) + 1:03d}",
                        "item_name": name,
                        "quantity": qty,
                        "unit": unit,
                        "required_date": str(date.today()),
                        "specification": spec,
                        "category": "Rolling Stock",
                    })
                    st.success("Requisition added!")

        st.dataframe(pd.DataFrame(st.session_state.reqs), use_container_width=True)
        sel = st.selectbox("Select Requisition to Draft RFQ", [f"{r['req_id']} - {r['item_name']}" for r in st.session_state.reqs])
        r = next(x for x in st.session_state.reqs if f"{x['req_id']} - {x['item_name']}" == sel)
        rfq_text = st.text_area(
            "Editable RFQ Draft",
            f"RFQ for {r['item_name']}\nQty: {r['quantity']} {r['unit']}\nSpec: {r['specification']}\nInclude: Base price (INR lakh), GST %, Freight (INR lakh), Lead time (days).",
            height=180,
        )
        if st.button("🚀 Issue & Save RFQ"):
            st.session_state.rfqs.append({"item": r["item_name"], "text": rfq_text})
            st.session_state.audit.append({"time": datetime.now().strftime("%H:%M"), "role": st.session_state.user_role, "action": f"Issued RFQ for {r['item_name']}."})
            st.success("RFQ logged successfully!")
        st.markdown('</div>', unsafe_allow_html=True)

    # ---------- MODULE 3: QUOTATION EXTRACTOR ----------
    elif st.session_state.active_module == "ext":
        st.markdown('<div class="module-animate">', unsafe_allow_html=True)
        st.markdown("## 📄 PDF / Excel Quotation Extractor")
        up = st.file_uploader("Upload Vendor Quote (PDF, XLSX, CSV)", type=["pdf", "xlsx", "csv"])
        if up:
            df_new = extract_from_pdf(up) if up.name.lower().endswith(".pdf") else extract_from_excel(up)
            if not df_new.empty:
                st.dataframe(df_new, use_container_width=True)
                fl = flag_missing_fields(df_new)
                if fl:
                    st.warning(f"Missing fields flagged: {fl}")
                if st.button("➕ Add to Active Quotations"):
                    st.session_state.quotes = pd.concat([st.session_state.quotes, df_new], ignore_index=True)
                    st.session_state.audit.append({"time": datetime.now().strftime("%H:%M"), "role": st.session_state.user_role, "action": f"Ingested quote {up.name}."})
                    st.success("Quote added!")

        st.subheader("Active Quotations & Gap Detection")
        for f in flag_missing_fields(st.session_state.quotes):
            st.error(f"**{f['vendor_name']}** missing: {', '.join(f['missing_fields'])}")
        st.dataframe(st.session_state.quotes, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ---------- MODULE 4: COMPARATIVE STATEMENT ----------
    elif st.session_state.active_module == "mat":
        st.markdown('<div class="module-animate">', unsafe_allow_html=True)
        st.markdown("## 📋 Comparative Statement & Landed Cost Matrix")
        comp = compute_landed_cost(st.session_state.quotes)
        st.dataframe(comp, use_container_width=True)
        st.download_button(
            "⬇️ Download Comparative CSV",
            comp.to_csv(index=False).encode("utf-8"),
            "procureai_comparative_statement.csv",
            "text/csv",
        )
        st.markdown('</div>', unsafe_allow_html=True)

    # ---------- MODULE 5: AI ADVISOR ROBOT & RANKING ----------
    elif st.session_state.active_module == "rank":
        st.markdown('<div class="module-animate">', unsafe_allow_html=True)
        st.markdown("## 🤖 ProcureBot — AI Advisor & Logical Comparison")

        # Weight sliders
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        wc = c1.slider("Cost Priority %", 0, 100, 40) / 100.0
        wd = c2.slider("Delivery Speed %", 0, 100, 25) / 100.0
        wq = c3.slider("Quality Priority %", 0, 100, 20) / 100.0
        wr = c4.slider("Reliability %", 0, 100, 15) / 100.0

        non_comp = st.session_state.quotes[
            st.session_state.quotes["technical_compliant"] == False
        ]["vendor_name"].tolist()
        if non_comp:
            st.session_state.overrides = st.multiselect(
                "Human-in-the-Loop Override (include non-compliant vendor):",
                non_comp,
                default=st.session_state.overrides,
            )
        st.markdown('</div>', unsafe_allow_html=True)

        ranked = rank_vendors(
            st.session_state.quotes, wc, wd, wq, wr, st.session_state.overrides
        )
        elig = ranked[ranked["is_eligible"]]

        # AI Advisor Robot Panel
        b_col1, b_col2 = st.columns([0.9, 3.1])
        with b_col1:
            st.markdown(ROBOT_SVG, unsafe_allow_html=True)
            st.markdown(
                "<div style='text-align:center; font-family:Orbitron,sans-serif; color:#00f0ff; font-size:0.85rem;'>PROCUREBOT v2.7</div>",
                unsafe_allow_html=True,
            )
        with b_col2:
            st.markdown('<div class="bot-card">', unsafe_allow_html=True)
            if not elig.empty:
                top = elig.iloc[0]
                st.markdown(
                    f"**Logical Recommendation:** Based on your priorities, I recommend **{top['vendor_name']}** "
                    f"with an explainable score of **{top['final_score']}/100**. Ask me below to compare cost, delivery speed, or risks!"
                )
            else:
                st.warning("No eligible vendors found. Fix missing fields or review compliance.")

            qp1, qp2, qp3 = st.columns(3)
            with qp1:
                if st.button("💰 Who is cheapest?"):
                    st.session_state.bot_history.append(("Who is cheapest?", advisor_bot_reply("cheap", ranked)))
            with qp2:
                if st.button("⚡ Fastest delivery?"):
                    st.session_state.bot_history.append(("Fastest delivery?", advisor_bot_reply("fast", ranked)))
            with qp3:
                if st.button("🚨 Show risks"):
                    st.session_state.bot_history.append(("Show risks", advisor_bot_reply("risk", ranked)))

            user_q = st.text_input("Ask ProcureBot anything (e.g., 'compare cost vs risk'):")
            if st.button("💬 Ask Advisor"):
                if user_q.strip():
                    st.session_state.bot_history.append((user_q, advisor_bot_reply(user_q, ranked)))

            for uq, ba in reversed(st.session_state.bot_history[-3:]):
                st.info(f"**You:** {uq}\n\n{ba}")
            st.markdown('</div>', unsafe_allow_html=True)

        # Good vs Bad Logical Comparison Cards
        st.subheader("⚖️ Good vs Bad — Side-by-Side Vendor Breakdown")
        if not elig.empty:
            min_c = elig["landed_cost_lakh"].min()
            min_l = elig["lead_time_days"].min()
        else:
            min_c, min_l = 0, 0

        for _, row in ranked.iterrows():
            pros, cons = get_pros_cons(row, min_c, min_l)
            status_badge = "✅ ELIGIBLE" if row["is_eligible"] else "🚫 EXCLUDED"
            score_txt = f"{row['final_score']}/100" if pd.notna(row["final_score"]) else "N/A"
            pros_html = "".join([f'<span class="pro-pill">✓ {p}</span>' for p in pros]) or "<span style='color:#8ea4c8;'>None</span>"
            cons_html = "".join([f'<span class="con-pill">✗ {c}</span>' for c in cons]) or "<span style='color:#69f0ae;'>No major drawbacks</span>"

            st.markdown(
                f'<div class="glass-card">'
                f'<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">'
                f'<span style="font-family:Orbitron,sans-serif; font-size:1.05rem; color:#ffffff;">{row["vendor_name"]}</span>'
                f'<span style="color:#00f0ff; font-family:Orbitron,sans-serif;">{status_badge} | Score: {score_txt}</span>'
                f'</div>'
                f'<div style="margin-bottom:6px;"><b style="color:#69f0ae;">GOOD:</b> {pros_html}</div>'
                f'<div><b style="color:#ff80ab;">BAD:</b> {cons_html}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

        # Manager Approval
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        note = st.text_input("Manager Approval Justification (required to log decision — no auto-PO)")
        if st.button("✅ Approve & Log Decision"):
            if note and not elig.empty:
                st.session_state.audit.append({
                    "time": datetime.now().strftime("%H:%M"),
                    "role": st.session_state.user_role,
                    "action": f"Approved {elig.iloc[0]['vendor_name']}: {note}",
                })
                st.success("Decision logged securely to the Audit Trail!")
            else:
                st.warning("Please enter an approval reason first.")
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
