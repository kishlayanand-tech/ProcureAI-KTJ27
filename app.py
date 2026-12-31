import hashlib
import json
import os
import random
import smtplib
import time
from datetime import datetime
from email.mime.text import MIMEText

import pandas as pd
import streamlit as st

try:
    import pdfplumber
except ImportError:
    pdfplumber = None

# =====================================================================
# 1. PAGE CONFIG (Sidebar hidden for clean full-screen Feature Hub)
# =====================================================================
st.set_page_config(
    page_title="ProcureAI | IIT KGP Kshitij '27",
    page_icon="🚆",
    layout="wide",
    initial_sidebar_state="collapsed",
)

USERS_FILE = "procureai_users.json"


# =====================================================================
# 2. PROPER ROBOTIC HAND CURSOR + THEME + NO SIDEBAR
# =====================================================================
def inject_theme_and_robot_hand_cursor():
    st.markdown(
        """
        <style>
        /* Hide sidebar completely so all features live on the main Feature Hub */
        [data-testid="stSidebar"], [data-testid="collapsedControl"] {
            display: none !important;
        }
        .stApp {
            background: radial-gradient(circle at top left, #0a1f3d 0%, #050d1e 55%, #020611 100%);
            color: #e6f1ff;
        }
        @media (pointer: fine) {
            html, body, .stApp, * {
                cursor: none !important;
            }
        }
        .glass-card {
            background: rgba(12, 28, 58, 0.72);
            border: 1px solid rgba(0, 240, 255, 0.28);
            border-radius: 18px;
            padding: 20px 22px;
            backdrop-filter: blur(14px);
            box-shadow: 0 8px 28px rgba(0, 0, 0, 0.42);
            margin-bottom: 14px;
        }
        .hub-card {
            background: rgba(10, 25, 52, 0.8);
            border: 1px solid rgba(0, 240, 255, 0.3);
            border-radius: 20px;
            padding: 24px 20px 18px 20px;
            text-align: center;
            min-height: 225px;
            backdrop-filter: blur(14px);
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
            margin-bottom: 10px;
        }
        .hub-card h3 {
            color: #00F0FF;
            margin: 12px 0 6px 0;
            font-size: 1.15rem;
        }
        .hub-card p {
            color: #94a3b8;
            font-size: 0.86rem;
            line-height: 1.4;
            margin: 0;
        }
        .kpi-value {
            font-size: 2rem;
            font-weight: 800;
            color: #00F0FF;
            line-height: 1.1;
        }
        .kpi-label {
            font-size: 0.82rem;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 0.08em;
        }
        .badge-good {
            background: rgba(0, 230, 118, 0.15);
            border: 1px solid #00E676;
            color: #00E676;
            padding: 4px 10px;
            border-radius: 999px;
            font-size: 0.78rem;
            display: inline-block;
            margin-right: 6px;
        }
        .badge-bad {
            background: rgba(255, 75, 75, 0.15);
            border: 1px solid #FF4B4B;
            color: #FF4B4B;
            padding: 4px 10px;
            border-radius: 999px;
            font-size: 0.78rem;
            display: inline-block;
            margin-right: 6px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.iframe(
        """
        <script>
        const doc = window.parent.document;

        // Remove any previous cursor elements
        ['robot-cursor-root', 'water-cursor-dot', 'robot-hand-root'].forEach((id) => {
            const el = doc.getElementById(id);
            if (el) el.remove();
        });

        if (!doc.getElementById('robot-hand-style')) {
            const style = doc.createElement('style');
            style.id = 'robot-hand-style';
            style.innerHTML = `
                #robot-hand-root {
                    position: fixed;
                    left: -100px;
                    top: -100px;
                    width: 48px;
                    height: 48px;
                    pointer-events: none;
                    z-index: 2147483647;
                    transform: translate(-14px, -6px);
                    filter: drop-shadow(0 0 8px rgba(0, 240, 255, 0.9));
                    transition: transform 0.06s linear;
                }
                #robot-hand-root.hovering svg {
                    transform: scale(1.18) rotate(-8deg);
                    filter: drop-shadow(0 0 14px rgba(123, 97, 255, 1));
                }
                #robot-hand-root svg {
                    transition: transform 0.14s ease;
                }
                .hand-wave {
                    position: fixed;
                    pointer-events: none;
                    z-index: 2147483645;
                    border-radius: 50%;
                    border: 2px solid rgba(0, 240, 255, 0.9);
                    box-shadow: 0 0 16px rgba(0, 240, 255, 0.5);
                    transform: translate(-50%, -50%);
                    animation: handWaveExpand 0.75s cubic-bezier(0.16, 1, 0.3, 1) forwards;
                }
                .hand-click-pop {
                    position: fixed;
                    pointer-events: none;
                    z-index: 2147483646;
                    transform: translate(-50%, -50%);
                    padding: 4px 11px;
                    border-radius: 999px;
                    background: rgba(10, 25, 47, 0.95);
                    border: 1px solid #00F0FF;
                    color: #00F0FF;
                    font-family: monospace;
                    font-size: 11px;
                    font-weight: 700;
                    box-shadow: 0 0 14px rgba(0, 240, 255, 0.85);
                    animation: handPop 0.65s ease-out forwards;
                }
                @keyframes handWaveExpand {
                    0% { width: 10px; height: 10px; opacity: 0.95; }
                    100% { width: 88px; height: 88px; opacity: 0; }
                }
                @keyframes handPop {
                    0% { opacity: 1; transform: translate(-50%, -50%) scale(0.75); }
                    100% { opacity: 0; transform: translate(-50%, -175%) scale(1.08); }
                }
            `;
            doc.head.appendChild(style);
        }

        const hand = doc.createElement('div');
        hand.id = 'robot-hand-root';
        hand.innerHTML = `
            <svg width="44" height="44" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg">
                <!-- Wrist / Forearm Servo -->
                <rect x="17" y="34" width="14" height="9" rx="2.5" fill="#0A192F" stroke="#3B82F6" stroke-width="2"/>
                <line x1="20" y1="38.5" x2="28" y2="38.5" stroke="#00F0FF" stroke-width="2" stroke-linecap="round"/>
                <!-- Palm Plate -->
                <path d="M15 21C15 19.3 16.3 18 18 18H30C31.7 18 33 19.3 33 21V31C33 32.7 31.7 34 30 34H18C16.3 34 15 32.7 15 31V21Z"
                      fill="#0D2240" stroke="#00F0FF" stroke-width="2"/>
                <!-- Glowing Core inside Palm -->
                <circle cx="24" cy="26" r="3.4" fill="#00F0FF"/>
                <circle cx="24" cy="26" r="5.5" stroke="#3B82F6" stroke-width="1.2" stroke-dasharray="2 2"/>
                <!-- Index Finger (Pointing tip) -->
                <rect x="17.5" y="4" width="4.2" height="14" rx="2" fill="#0A192F" stroke="#00F0FF" stroke-width="1.8"/>
                <circle cx="19.6" cy="6.2" r="1.4" fill="#00F0FF"/>
                <!-- Middle Finger -->
                <rect x="23" y="8" width="4.2" height="10" rx="2" fill="#0A192F" stroke="#00F0FF" stroke-width="1.8"/>
                <!-- Ring Finger -->
                <rect x="28.5" y="10" width="4.2" height="8" rx="2" fill="#0A192F" stroke="#3B82F6" stroke-width="1.8"/>
                <!-- Thumb -->
                <path d="M15 26L8 21C6.8 20.1 6.5 18.4 7.4 17.2C8.3 16 10 15.8 11.2 16.7L15 19.6"
                      fill="#0A192F" stroke="#00F0FF" stroke-width="1.8" stroke-linejoin="round"/>
            </svg>
        `;
        doc.body.appendChild(hand);

        doc.addEventListener('mousemove', (e) => {
            hand.style.left = e.clientX + 'px';
            hand.style.top = e.clientY + 'px';
            const interactive = e.target.closest('button, a, input, select, textarea, [role="button"]');
            hand.classList.toggle('hovering', !!interactive);
        });

        doc.addEventListener('mousedown', (e) => {
            const wave = doc.createElement('div');
            wave.className = 'hand-wave';
            wave.style.left = e.clientX + 'px';
            wave.style.top = e.clientY + 'px';
            doc.body.appendChild(wave);
            setTimeout(() => wave.remove(), 750);

            const target = e.target.closest('button, a, [role="button"]');
            if (!target) return;
            const pop = doc.createElement('div');
            pop.className = 'hand-click-pop';
            const label = (target.innerText || 'LOCKED').trim().slice(0, 18);
            pop.innerText = '⚡ LOCKED: ' + label;
            pop.style.left = e.clientX + 'px';
            pop.style.top = e.clientY + 'px';
            doc.body.appendChild(pop);
            setTimeout(() => pop.remove(), 650);
        });
        </script>
        """,
        height=1,
    )


# =====================================================================
# 3. PERSISTENT USER ACCOUNTS, 5-ATTEMPT LOCKOUT & GMAIL OTP RESET
# =====================================================================
def hash_pwd(pwd: str) -> str:
    return hashlib.sha256(pwd.encode("utf-8")).hexdigest()


def load_users() -> dict:
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    default_users = {
        "admin": {
            "pwd_hash": hash_pwd("procure2027"),
            "email": "team-arerona@gmail.com",
            "role": "Lead Procurement Officer",
            "hint": "App name + year (lowercase)",
        }
    }
    save_users(default_users)
    return default_users


def save_users(users: dict):
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=2)


def send_otp_email(to_email: str, otp: str) -> tuple[bool, str]:
    sender = os.getenv("GMAIL_SENDER", "")
    app_pwd = os.getenv("GMAIL_APP_PASSWORD", "")
    try:
        if not sender:
            sender = st.secrets.get("GMAIL_SENDER", "")
        if not app_pwd:
            app_pwd = st.secrets.get("GMAIL_APP_PASSWORD", "")
    except Exception:
        pass

    if not sender or not app_pwd:
        return True, f"DEMO MODE (no Gmail App Password set): Your OTP is **`{otp}`**"

    try:
        msg = MIMEText(
            f"Your ProcureAI password reset OTP is: {otp}\n\n"
            "This code expires in 5 minutes. Do not share it with anyone."
        )
        msg["Subject"] = "ProcureAI — Password Reset OTP"
        msg["From"] = sender
        msg["To"] = to_email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender, app_pwd)
            server.send_message(msg)
        return True, f"OTP sent to **{to_email}**. Check your Gmail inbox!"
    except Exception as e:
        return False, f"Failed to send email: {e}"


def init_state():
    defaults = {
        "authenticated": False,
        "current_user": None,
        "auth_role": None,
        "active_page": "hub",
        "failed_attempts": 0,
        "lockout_until": 0.0,
        "otp_code": None,
        "otp_user": None,
        "otp_expiry": 0.0,
        "requisitions": [
            {
                "ID": "REQ-2027-01",
                "Item": "Bogie Side Frame Assembly (IS 2062)",
                "Qty": 40,
                "Unit": "Sets",
                "Spec": "RDSO/2020/CG-04 compliant, ultrasonic tested",
            }
        ],
        "rfq_text": (
            "RFQ REF: TEXMACO-KTJ-2027-01\n"
            "Item: Bogie Side Frame Assembly (IS 2062)\n"
            "Quantity: 40 Sets\n"
            "Mandatory Terms: Quote Base Price, GST%, Freight, Lead Time (days), and ISO/RDSO Compliance.\n"
            "Delivery Location: Texmaco Rail Plant, Belgharia / Agarpara."
        ),
        "vendors": pd.DataFrame(
            [
                {
                    "Vendor": "Bharat Rail Castings",
                    "Base Price (₹ Lakh)": 42.0,
                    "GST (%)": 18.0,
                    "Freight (₹ Lakh)": 1.8,
                    "Lead Time (Days)": 28,
                    "Quality (/100)": 92,
                    "Reliability (/100)": 89,
                    "Data Gap": "None",
                    "Pros": "RDSO certified, high metallurgical quality",
                    "Cons": "Slightly higher base price",
                },
                {
                    "Vendor": "Eastern Steel Works",
                    "Base Price (₹ Lakh)": 39.5,
                    "GST (%)": 18.0,
                    "Freight (₹ Lakh)": 3.6,
                    "Lead Time (Days)": 42,
                    "Quality (/100)": 81,
                    "Reliability (/100)": 78,
                    "Data Gap": "None",
                    "Pros": "Lowest base price quoted",
                    "Cons": "High freight & slower delivery",
                },
                {
                    "Vendor": "Metro Forge India",
                    "Base Price (₹ Lakh)": 40.8,
                    "GST (%)": 18.0,
                    "Freight (₹ Lakh)": 2.0,
                    "Lead Time (Days)": 21,
                    "Quality (/100)": 88,
                    "Reliability (/100)": 91,
                    "Data Gap": "Missing warranty clause",
                    "Pros": "Fastest delivery, strong reliability",
                    "Cons": "Warranty clause missing in PDF",
                },
            ]
        ),
        "audit_log": [
            {
                "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Actor": "System",
                "Action": "Initialized ProcureAI v4 with Feature Hub & Robotic Hand Cursor.",
            }
        ],
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def log_audit(action: str):
    st.session_state.audit_log.insert(
        0,
        {
            "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Actor": f"{st.session_state.current_user} ({st.session_state.auth_role})",
            "Action": action,
        },
    )


def render_auth_gate():
    users = load_users()
    st.markdown(
        """
        <div class='glass-card' style='text-align:center; padding: 26px;'>
            <h1 style='color:#00F0FF; margin-bottom:4px;'>🚆 ProcureAI</h1>
            <p style='color:#94a3b8; font-size:0.95rem; margin:0;'>
                Secure Access Portal • IIT Kharagpur Kshitij 2027 • Team <b>Arerona</b>
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    _, col_c, _ = st.columns([1, 1.5, 1])
    with col_c:
        tab_login, tab_signup, tab_reset = st.tabs(
            ["🔐 Sign In", "🆕 Create Account", "📧 Forgot Password (OTP)"]
        )

        with tab_login:
            now = time.time()
            if st.session_state.lockout_until > now:
                remaining = int(st.session_state.lockout_until - now)
                st.error(f"⛔ Too many wrong attempts! Portal locked for **{remaining}s**.")
                if st.button("🔄 Refresh Lockout Timer", width="stretch"):
                    st.rerun()
            else:
                uid = st.text_input("User ID", placeholder="e.g., admin").strip().lower()
                pwd = st.text_input("Password", type="password", placeholder="Enter your password")
                if uid in users:
                    st.caption(f"💡 Password Reminder: *{users[uid]['hint']}*")
                if st.button("🔓 Sign In to ProcureAI", type="primary", width="stretch"):
                    if uid not in users:
                        st.error("❌ User ID not found. Go to **Create Account** to register first.")
                    elif hash_pwd(pwd) == users[uid]["pwd_hash"]:
                        st.session_state.authenticated = True
                        st.session_state.current_user = uid
                        st.session_state.auth_role = users[uid]["role"]
                        st.session_state.active_page = "hub"
                        st.session_state.failed_attempts = 0
                        log_audit("Signed in successfully.")
                        st.rerun()
                    else:
                        st.session_state.failed_attempts += 1
                        left = 5 - st.session_state.failed_attempts
                        if left <= 0:
                            st.session_state.lockout_until = time.time() + 60
                            st.session_state.failed_attempts = 0
                            st.error("⛔ 5 wrong attempts! Portal locked for 60 seconds.")
                        else:
                            st.error(f"❌ Wrong password! **{left}** attempt(s) left before 60s lockout.")

        with tab_signup:
            new_uid = st.text_input("Choose a Unique User ID", placeholder="e.g., kishlay17").strip().lower()
            new_email = st.text_input("Gmail Address (for OTP recovery)", placeholder="you@gmail.com").strip()
            new_role = st.selectbox("Select Role", ["Lead Procurement Officer", "Senior Manager", "Technical Auditor"])
            new_pwd = st.text_input("Create Password (min 4 chars)", type="password", key="su_pwd")
            new_pwd2 = st.text_input("Confirm Password", type="password", key="su_pwd2")
            new_hint = st.text_input("Password Reminder Hint", placeholder="e.g., My bike + 2027")
            if st.button("✅ Create Account", type="primary", width="stretch"):
                if not new_uid or " " in new_uid:
                    st.error("User ID cannot be empty or contain spaces.")
                elif new_uid in users:
                    st.error(f"User ID **`{new_uid}`** already exists. Pick another.")
                elif len(new_pwd) < 4:
                    st.error("Password must be at least 4 characters.")
                elif new_pwd != new_pwd2:
                    st.error("Passwords do not match.")
                elif "@" not in new_email:
                    st.error("Please enter a valid Gmail address.")
                else:
                    users[new_uid] = {
                        "pwd_hash": hash_pwd(new_pwd),
                        "email": new_email,
                        "role": new_role,
                        "hint": new_hint or "No hint set",
                    }
                    save_users(users)
                    st.success(f"🎉 Account **`{new_uid}`** created! Switch to **Sign In** to log in.")

        with tab_reset:
            r_uid = st.text_input("Your User ID", key="rst_uid").strip().lower()
            r_email = st.text_input("Registered Gmail Address", key="rst_email").strip()
            if st.button("📨 Send 6-Digit OTP", width="stretch"):
                if r_uid not in users:
                    st.error("User ID not found.")
                elif users[r_uid]["email"].lower() != r_email.lower():
                    st.error("That Gmail address does not match this User ID.")
                else:
                    otp = f"{random.randint(100000, 999999)}"
                    st.session_state.otp_code = otp
                    st.session_state.otp_user = r_uid
                    st.session_state.otp_expiry = time.time() + 300
                    ok, msg = send_otp_email(r_email, otp)
                    st.success(msg) if ok else st.error(msg)
            entered_otp = st.text_input("Enter 6-Digit OTP", key="rst_otp")
            reset_pwd = st.text_input("New Password", type="password", key="rst_pwd")
            if st.button("🔑 Verify OTP & Reset Password", type="primary", width="stretch"):
                if (
                    st.session_state.otp_code
                    and st.session_state.otp_user == r_uid
                    and entered_otp.strip() == st.session_state.otp_code
                    and time.time() <= st.session_state.otp_expiry
                ):
                    if len(reset_pwd) < 4:
                        st.error("Password must be at least 4 characters.")
                    else:
                        users[r_uid]["pwd_hash"] = hash_pwd(reset_pwd)
                        save_users(users)
                        st.session_state.lockout_until = 0.0
                        st.session_state.failed_attempts = 0
                        st.session_state.otp_code = None
                        st.success("✅ Password reset! Go to **Sign In** and log in.")
                else:
                    st.error("❌ Invalid or expired OTP.")


# =====================================================================
# 4. FEATURE HUB (SECOND INTERFACE AFTER LOGIN — UNIQUE LOGOS)
# =====================================================================
FEATURE_CARDS = [
    {
        "key": "dashboard",
        "title": "Command Dashboard",
        "desc": "Live KPI metrics, vendor score charts, landed cost overview, and real-time audit trail.",
        "svg": "<svg width='58' height='58' viewBox='0 0 64 64' fill='none'><rect x='8' y='12' width='48' height='40' rx='8' stroke='#00F0FF' stroke-width='3' fill='rgba(0,240,255,0.1)'/><rect x='17' y='32' width='7' height='13' rx='2' fill='#00F0FF'/><rect x='28.5' y='24' width='7' height='21' rx='2' fill='#3B82F6'/><rect x='40' y='19' width='7' height='26' rx='2' fill='#00E676'/></svg>",
    },
    {
        "key": "rfq",
        "title": "Requisition & RFQ",
        "desc": "Create rolling-stock material requisitions and auto-draft standardized editable RFQs.",
        "svg": "<svg width='58' height='58' viewBox='0 0 64 64' fill='none'><path d='M16 10h24l10 10v34H16V10z' stroke='#00F0FF' stroke-width='3' fill='rgba(0,240,255,0.1)'/><path d='M24 28h16M24 36h16M24 44h10' stroke='#3B82F6' stroke-width='3' stroke-linecap='round'/></svg>",
    },
    {
        "key": "extractor",
        "title": "Quotation Extractor",
        "desc": "Upload PDF, Excel, or CSV vendor quotes and auto-flag missing GST, freight, or warranty.",
        "svg": "<svg width='58' height='58' viewBox='0 0 64 64' fill='none'><circle cx='32' cy='32' r='22' stroke='#00F0FF' stroke-width='3' fill='rgba(0,240,255,0.08)'/><path d='M32 20v18m0 0l-7-7m7 7l7-7' stroke='#00E676' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/><path d='M21 44h22' stroke='#3B82F6' stroke-width='3' stroke-linecap='round'/></svg>",
    },
    {
        "key": "matrix",
        "title": "Comparative Matrix",
        "desc": "Side-by-side normalized Total Landed Cost comparison table with one-click CSV export.",
        "svg": "<svg width='58' height='58' viewBox='0 0 64 64' fill='none'><rect x='10' y='12' width='44' height='40' rx='6' stroke='#00F0FF' stroke-width='3' fill='rgba(0,240,255,0.1)'/><path d='M10 25h44M10 38h44M26 25v27M41 25v27' stroke='#3B82F6' stroke-width='2.5'/></svg>",
    },
    {
        "key": "procurebot",
        "title": "ProcureBot AI & Approval",
        "desc": "Weighted scoring sliders, AI Q&A advisor, pros/cons cards, and manager override logging.",
        "svg": "<svg width='58' height='58' viewBox='0 0 64 64' fill='none'><rect x='14' y='18' width='36' height='28' rx='9' stroke='#00F0FF' stroke-width='3' fill='rgba(0,240,255,0.1)'/><circle cx='26' cy='32' r='3.5' fill='#00E676'/><circle cx='38' cy='32' r='3.5' fill='#00E676'/><path d='M32 10v8M10 32h4M50 32h4' stroke='#7B61FF' stroke-width='3' stroke-linecap='round'/></svg>",
    },
]


def render_feature_hub():
    h1, h2 = st.columns([4, 1])
    with h1:
        st.markdown(
            f"""
            <h1 style='color:#00F0FF; margin:0;'>🚆 ProcureAI Feature Hub</h1>
            <p style='color:#94a3b8; margin-top:4px;'>
                Welcome, <b style='color:#e6f1ff;'>{st.session_state.current_user}</b> ({st.session_state.auth_role}) —
                Select a module below to launch it.
            </p>
            """,
            unsafe_allow_html=True,
        )
    with h2:
        st.write("")
        if st.button("🔒 Sign Out", width="stretch"):
            log_audit("Signed out.")
            st.session_state.authenticated = False
            st.session_state.active_page = "hub"
            st.rerun()

    st.write("")
    row1 = st.columns(3)
    for col, card in zip(row1, FEATURE_CARDS[:3]):
        with col:
            st.markdown(
                f"<div class='hub-card'>{card['svg']}<h3>{card['title']}</h3><p>{card['desc']}</p></div>",
                unsafe_allow_html=True,
            )
            if st.button(f"Open {card['title']}", key=f"btn_{card['key']}", type="primary", width="stretch"):
                st.session_state.active_page = card["key"]
                st.rerun()

    st.write("")
    _, c_left, c_right, _ = st.columns([0.5, 1.5, 1.5, 0.5])
    for col, card in zip([c_left, c_right], FEATURE_CARDS[3:]):
        with col:
            st.markdown(
                f"<div class='hub-card'>{card['svg']}<h3>{card['title']}</h3><p>{card['desc']}</p></div>",
                unsafe_allow_html=True,
            )
            if st.button(f"Open {card['title']}", key=f"btn_{card['key']}", type="primary", width="stretch"):
                st.session_state.active_page = card["key"]
                st.rerun()


# =====================================================================
# 5. SCORING & LANDED COST HELPER
# =====================================================================
def compute_vendor_metrics(df: pd.DataFrame, w_cost: int, w_speed: int, w_qual: int, w_rel: int) -> pd.DataFrame:
    out = df.copy()
    out["Total Landed Cost (₹ Lakh)"] = (
        out["Base Price (₹ Lakh)"] * (1 + out["GST (%)"] / 100.0) + out["Freight (₹ Lakh)"]
    ).round(2)
    min_c, max_c = out["Total Landed Cost (₹ Lakh)"].min(), out["Total Landed Cost (₹ Lakh)"].max()
    min_d, max_d = out["Lead Time (Days)"].min(), out["Lead Time (Days)"].max()
    out["Cost Score"] = 100.0 if max_c == min_c else 100.0 * (max_c - out["Total Landed Cost (₹ Lakh)"]) / (max_c - min_c)
    out["Speed Score"] = 100.0 if max_d == min_d else 100.0 * (max_d - out["Lead Time (Days)"]) / (max_d - min_d)
    total_w = max(w_cost + w_speed + w_qual + w_rel, 1)
    out["Explainable Score (/100)"] = (
        (
            out["Cost Score"] * w_cost
            + out["Speed Score"] * w_speed
            + out["Quality (/100)"] * w_qual
            + out["Reliability (/100)"] * w_rel
        )
        / total_w
    ).round(1)
    return out.sort_values("Explainable Score (/100)", ascending=False).reset_index(drop=True)


# =====================================================================
# 6. MAIN ROUTER
# =====================================================================
inject_theme_and_robot_hand_cursor()
init_state()

if not st.session_state.authenticated:
    render_auth_gate()
    st.stop()

if st.session_state.active_page == "hub":
    render_feature_hub()
    st.stop()

top_l, top_r = st.columns([1.4, 4])
with top_l:
    if st.button("⬅ Back to Feature Hub", width="stretch"):
        st.session_state.active_page = "hub"
        st.rerun()
with top_r:
    st.caption(f"Logged in as **`{st.session_state.current_user}`** ({st.session_state.auth_role})")

scored_df = compute_vendor_metrics(st.session_state.vendors, 35, 25, 25, 15)
page = st.session_state.active_page

if page == "dashboard":
    st.title("📊 Command Dashboard")
    k1, k2, k3, k4 = st.columns(4)
    gaps = int((st.session_state.vendors["Data Gap"] != "None").sum())
    with k1:
        st.markdown(f"<div class='glass-card'><div class='kpi-label'>Requisitions</div><div class='kpi-value'>{len(st.session_state.requisitions)}</div></div>", unsafe_allow_html=True)
    with k2:
        st.markdown("<div class='glass-card'><div class='kpi-label'>RFQs Issued</div><div class='kpi-value'>1</div></div>", unsafe_allow_html=True)
    with k3:
        st.markdown(f"<div class='glass-card'><div class='kpi-label'>Quotations</div><div class='kpi-value'>{len(st.session_state.vendors)}</div></div>", unsafe_allow_html=True)
    with k4:
        st.markdown(f"<div class='glass-card'><div class='kpi-label'>Flagged Data Gaps</div><div class='kpi-value'>{gaps}</div></div>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Explainable Score (/100)")
        st.bar_chart(scored_df.set_index("Vendor")["Explainable Score (/100)"])
    with c2:
        st.subheader("Total Landed Cost (₹ Lakh)")
        st.bar_chart(scored_df.set_index("Vendor")["Total Landed Cost (₹ Lakh)"])

    st.subheader("Real-Time System Audit Trail")
    st.dataframe(pd.DataFrame(st.session_state.audit_log), width="stretch")

elif page == "rfq":
    st.title("📝 Material Requisition & Editable RFQ")
    with st.form("req_form"):
        item = st.text_input("Item Name", "Coupler Knuckle Assembly")
        c1, c2 = st.columns(2)
        qty = c1.number_input("Quantity", min_value=1, value=25)
        unit = c2.selectbox("Unit", ["Sets", "Nos", "MT", "Kg"])
        spec = st.text_area("Technical Specification", "RDSO compliant, proof-load tested")
        if st.form_submit_button("Add Requisition & Update RFQ", type="primary"):
            req_id = f"REQ-2027-{len(st.session_state.requisitions) + 1:02d}"
            st.session_state.requisitions.append({"ID": req_id, "Item": item, "Qty": qty, "Unit": unit, "Spec": spec})
            st.session_state.rfq_text = (
                f"RFQ REF: TEXMACO-KTJ-{req_id}\nItem: {item}\nQuantity: {qty} {unit}\n"
                f"Specification: {spec}\nMandatory Fields: Base Price, GST%, Freight, Lead Time, Quality/Warranty."
            )
            log_audit(f"Created requisition {req_id} for {qty} {unit} of {item}.")
            st.success(f"Added {req_id} and drafted RFQ!")
    st.subheader("Editable Standardized RFQ")
    st.session_state.rfq_text = st.text_area("RFQ Template", st.session_state.rfq_text, height=160)
    st.dataframe(pd.DataFrame(st.session_state.requisitions), width="stretch")

elif page == "extractor":
    st.title("📄 PDF / Excel / CSV Quotation Extractor")
    uploaded = st.file_uploader("Upload vendor quote (PDF, XLSX, CSV)", type=["pdf", "xlsx", "csv"])
    if uploaded is not None:
        if uploaded.name.endswith(".csv"):
            df_new = pd.read_csv(uploaded)
            st.success(f"Loaded CSV `{uploaded.name}` ({len(df_new)} rows).")
            st.dataframe(df_new, width="stretch")
        elif uploaded.name.endswith(".xlsx"):
            df_new = pd.read_excel(uploaded)
            st.success(f"Loaded Excel `{uploaded.name}` ({len(df_new)} rows).")
            st.dataframe(df_new, width="stretch")
        elif uploaded.name.endswith(".pdf") and pdfplumber is not None:
            with pdfplumber.open(uploaded) as pdf:
                text = "\n".join(p.extract_text() or "" for p in pdf.pages)
            st.text_area("Extracted PDF Text", text, height=200)
            missing = [k for k in ["GST", "Freight", "Warranty"] if k.lower() not in text.lower()]
            st.warning(f"⚠️ Flagged Missing Fields: {', '.join(missing)}") if missing else st.success("✅ All key commercial terms detected.")

    st.subheader("Quick-Add Vendor Quote Manually")
    with st.form("add_vendor"):
        v_name = st.text_input("Vendor Name")
        c1, c2, c3 = st.columns(3)
        base = c1.number_input("Base Price (₹ Lakh)", min_value=0.1, value=41.0)
        gst = c2.number_input("GST (%)", min_value=0.0, value=18.0)
        freight = c3.number_input("Freight (₹ Lakh)", min_value=0.0, value=2.0)
        c4, c5, c6 = st.columns(3)
        lead = c4.number_input("Lead Time (Days)", min_value=1, value=30)
        qual = c5.slider("Quality (/100)", 0, 100, 85)
        rel = c6.slider("Reliability (/100)", 0, 100, 85)
        gap = st.text_input("Data Gap (or 'None')", "None")
        if st.form_submit_button("Add Vendor Quote", type="primary") and v_name:
            new_row = pd.DataFrame([{
                "Vendor": v_name, "Base Price (₹ Lakh)": base, "GST (%)": gst, "Freight (₹ Lakh)": freight,
                "Lead Time (Days)": lead, "Quality (/100)": qual, "Reliability (/100)": rel,
                "Data Gap": gap or "None", "Pros": "Custom uploaded quotation", "Cons": "Verify technical compliance",
            }])
            st.session_state.vendors = pd.concat([st.session_state.vendors, new_row], ignore_index=True)
            log_audit(f"Added vendor quotation from {v_name}.")
            st.success(f"Added {v_name}!")

elif page == "matrix":
    st.title("📋 Comparative Statement Matrix")
    st.dataframe(scored_df, width="stretch")
    st.download_button(
        "⬇️ Export Comparative Matrix (CSV)",
        data=scored_df.to_csv(index=False).encode("utf-8"),
        file_name="ProcureAI_Comparative_Matrix.csv",
        mime="text/csv",
    )

elif page == "procurebot":
    st.title("🤖 ProcureBot AI Advisor & Human Approval")
    c1, c2, c3, c4 = st.columns(4)
    w_cost = c1.slider("Cost Weight", 0, 100, 35)
    w_speed = c2.slider("Delivery Speed Weight", 0, 100, 25)
    w_qual = c3.slider("Quality Weight", 0, 100, 25)
    w_rel = c4.slider("Reliability Weight", 0, 100, 15)

    ranked = compute_vendor_metrics(st.session_state.vendors, w_cost, w_speed, w_qual, w_rel)
    top_vendor = ranked.iloc[0]
    st.success(
        f"🏆 **ProcureBot Recommended:** **{top_vendor['Vendor']}** "
        f"(Score: **{top_vendor['Explainable Score (/100)']}/100**, "
        f"Landed Cost: **₹{top_vendor['Total Landed Cost (₹ Lakh)']} Lakh**)"
    )

    q = st.text_input("Ask ProcureBot (e.g., 'Who is cheapest?', 'Fastest delivery?', 'Show risks')")
    if q:
        ql = q.lower()
        if "cheap" in ql or "cost" in ql or "lowest" in ql:
            best = ranked.sort_values("Total Landed Cost (₹ Lakh)").iloc[0]
            st.info(f"💰 Lowest Total Landed Cost: **{best['Vendor']}** at **₹{best['Total Landed Cost (₹ Lakh)']} Lakh**.")
        elif "fast" in ql or "deliver" in ql or "lead" in ql:
            best = ranked.sort_values("Lead Time (Days)").iloc[0]
            st.info(f"⚡ Fastest Delivery: **{best['Vendor']}** in **{int(best['Lead Time (Days)'])} days**.")
        elif "risk" in ql or "gap" in ql:
            risky = ranked[ranked["Data Gap"] != "None"]
            st.warning("⚠️ Flagged Risks:\n" + "\n".join(f"- **{r['Vendor']}**: {r['Data Gap']}" for _, r in risky.iterrows())) if not risky.empty else st.info("✅ No flagged data gaps.")
        else:
            st.info(f"Based on your weights, **{top_vendor['Vendor']}** ranks #1 with score **{top_vendor['Explainable Score (/100)']}/100**.")

    st.subheader("Vendor Pros & Cons")
    for _, row in ranked.iterrows():
        st.markdown(
            f"""
            <div class='glass-card'>
                <h4 style='margin:0 0 6px 0; color:#00F0FF;'>{row['Vendor']} — {row['Explainable Score (/100)']}/100</h4>
                <span class='badge-good'>✅ {row['Pros']}</span>
                <span class='badge-bad'>⚠️ {row['Cons']}</span>
                <p style='color:#94a3b8; font-size:0.85rem; margin:8px 0 0 0;'>
                    Landed Cost: ₹{row['Total Landed Cost (₹ Lakh)']} Lakh • Lead Time: {int(row['Lead Time (Days)'])} days • Data Gap: {row['Data Gap']}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.subheader("Human-in-the-Loop Final Award / Override")
    chosen = st.selectbox("Select Vendor to Approve", ranked["Vendor"].tolist())
    justification = st.text_area("Mandatory Manager Justification")
    if st.button("✅ Record Final Approval", type="primary"):
        if not justification.strip():
            st.error("Please enter a justification before approving.")
        else:
            log_audit(f"Approved {chosen}. Justification: {justification.strip()}")
            st.success(f"Logged final approval for **{chosen}** in the System Audit Trail!")
