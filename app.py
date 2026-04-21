# ================================================
# CapFlow AI
# Capital Markets Payment Intelligence Platform
# ================================================
# Roles Demonstrated:
#   - Subject Matter Expert (SME)
#   - Business Analyst (BA)
#   - Product Owner (PO)
#   - AI Product Manager (AI PM)
#
# Domain: Capital Markets | Payments
# Regulatory: RBI | SEBI | AML | FATCA | ISO 20022
# ================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import datetime
import sys
import os
import textwrap

# Import all modules
from transaction_generator import generate_transactions
from risk_engine import calculate_risk
from anomaly_detector import detect_anomalies
from explainability import explain_anomaly, get_business_impact
from regulatory_checker import check_regulatory

# ================================================
# PAGE CONFIGURATION
# ================================================

st.set_page_config(
    page_title="CapFlow AI — Capital Markets Intelligence",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================================================
# GLOBAL STYLES
# ================================================

st.markdown("""
<style>

/* ---- Base ---- */
.stApp {
    background-color: #060d1a;
    color: #e2e8f0;
    font-family: 'Inter', sans-serif;
}

/* ---- Sidebar ---- */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1526 0%, #111827 100%);
    border-right: 1px solid #1e3a5f;
}

/* ---- KPI Cards ---- */
.kpi-card {
    background: linear-gradient(135deg, #0d2137 0%, #1a3a5c 100%);
    border: 1px solid #1e40af;
    border-radius: 14px;
    padding: 22px 16px;
    text-align: center;
    transition: transform 0.2s;
}
.kpi-card:hover {
    transform: translateY(-2px);
}
.kpi-value {
    font-size: 30px;
    font-weight: 800;
    color: #60a5fa;
    margin: 0;
    line-height: 1.2;
}
.kpi-label {
    font-size: 13px;
    color: #64748b;
    margin: 6px 0 0 0;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    font-weight: 600;
}
.kpi-sub {
    font-size: 12px;
    color: #475569;
    margin: 4px 0 0 0;
}

/* ---- Section Headers ---- */
.section-header {
    font-size: 18px;
    font-weight: 700;
    color: #60a5fa;
    border-bottom: 2px solid #1e3a5f;
    padding-bottom: 8px;
    margin: 24px 0 16px 0;
    letter-spacing: 0.5px;
}

/* ---- Alert Boxes ---- */
.alert-critical {
    background: linear-gradient(135deg, #3b0a0a, #5a1010);
    border: 1px solid #ef4444;
    border-left: 5px solid #ef4444;
    border-radius: 10px;
    padding: 14px 18px;
    margin: 8px 0;
    color: #fca5a5;
}
.alert-high {
    background: linear-gradient(135deg, #3b2000, #5a3a00);
    border: 1px solid #f59e0b;
    border-left: 5px solid #f59e0b;
    border-radius: 10px;
    padding: 14px 18px;
    margin: 8px 0;
    color: #fcd34d;
}
.alert-info {
    background: linear-gradient(135deg, #0a1f3b, #0d2137);
    border: 1px solid #3b82f6;
    border-left: 5px solid #3b82f6;
    border-radius: 10px;
    padding: 14px 18px;
    margin: 8px 0;
    color: #93c5fd;
}
.alert-success {
    background: linear-gradient(135deg, #022c22, #065f46);
    border: 1px solid #10b981;
    border-left: 5px solid #10b981;
    border-radius: 10px;
    padding: 14px 18px;
    margin: 8px 0;
    color: #6ee7b7;
}

/* ---- Insight Boxes ---- */
.insight-box {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    border: 1px solid #334155;
    border-radius: 14px;
    padding: 20px;
    margin: 8px 0;
    height: 100%;
}
.insight-title {
    font-size: 14px;
    font-weight: 700;
    color: #60a5fa;
    margin-bottom: 12px;
    padding-bottom: 8px;
    border-bottom: 1px solid #1e3a5f;
}
.insight-text {
    font-size: 14px;
    color: #94a3b8;
    line-height: 1.8;
}

/* ---- Anomaly Cards ---- */
.anomaly-card {
    background: linear-gradient(135deg, #1a0808, #2d1010);
    border: 1px solid #7f1d1d;
    border-left: 5px solid #ef4444;
    border-radius: 12px;
    padding: 18px;
    margin: 10px 0;
}

/* ---- Tag Pills ---- */
.tag-pill {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 600;
    margin: 3px;
}

/* ---- Buttons ---- */
.stButton > button {
    background: linear-gradient(135deg, #1e40af, #2563eb);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 24px;
    font-weight: 700;
    font-size: 14px;
    width: 100%;
    transition: all 0.2s;
    letter-spacing: 0.5px;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #2563eb, #3b82f6);
    transform: translateY(-1px);
    box-shadow: 0 4px 12px rgba(59,130,246,0.4);
}

/* ---- Tabs ---- */
.stTabs [data-baseweb="tab-list"] {
    background-color: #0d1526;
    border-radius: 12px;
    padding: 6px;
    gap: 4px;
    border: 1px solid #1e3a5f;
}
.stTabs [data-baseweb="tab"] {
    color: #64748b;
    font-weight: 600;
    font-size: 13px;
    border-radius: 8px;
    padding: 8px 16px;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #1e40af, #2563eb);
    color: white !important;
}

/* ---- Metrics ---- */
[data-testid="stMetric"] {
    background-color: #0d1526;
    border: 1px solid #1e3a5f;
    border-radius: 12px;
    padding: 16px;
}
[data-testid="stMetricValue"] {
    color: #60a5fa;
    font-weight: 800;
}

/* ---- DataFrame ---- */
.stDataFrame {
    border: 1px solid #1e3a5f;
    border-radius: 10px;
}

/* ---- Selectbox ---- */
.stSelectbox > div > div {
    background-color: #111827;
    border-color: #1e3a5f;
    color: white;
}

/* ---- Slider ---- */
.stSlider > div {
    color: #60a5fa;
}

/* ---- Welcome Page ---- */
.welcome-container {
    text-align: center;
    padding: 60px 40px;
    background: linear-gradient(135deg, #060d1a, #0d1526);
    border: 2px dashed #1e40af;
    border-radius: 20px;
    margin: 20px 0;
}

/* ---- Header ---- */
.main-header {
    background: linear-gradient(
        135deg,
        #060d1a 0%,
        #0d2137 50%,
        #1a3a5c 100%
    );
    border: 1px solid #1e40af;
    border-radius: 18px;
    padding: 32px 44px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}

/* ---- Roadmap Cards ---- */
.roadmap-card {
    background-color: #0d1526;
    border-radius: 14px;
    padding: 22px;
    height: 300px;
    overflow: hidden;
}

/* ---- Impact Cards ---- */
.impact-card {
    background-color: #0d1526;
    border-radius: 12px;
    padding: 22px;
    text-align: center;
}

/* ---- Header Branding ---- */
.branding-text {
    font-size: 13px;
    color: #60a5fa;
    font-weight: 600;
    letter-spacing: 1px;
    margin-top: 10px;
    border-top: 1px solid #1e3a5f;
    padding-top: 10px;
}
</style>
""", unsafe_allow_html=True)

# ================================================
# SESSION STATE INITIALISATION
# ================================================

if "transactions" not in st.session_state:
    st.session_state.transactions = pd.DataFrame()

if "generated" not in st.session_state:
    st.session_state.generated = False

if "total_generated" not in st.session_state:
    st.session_state.total_generated = 0

if "last_updated" not in st.session_state:
    st.session_state.last_updated = None

if "kill_switch_active" not in st.session_state:
    st.session_state.kill_switch_active = False

if "audit_log" not in st.session_state:
    st.session_state.audit_log = []

def add_audit_event(event):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    st.session_state.audit_log.insert(0, f"[{timestamp}] {event}")

if "walkthrough_step" not in st.session_state:
    st.session_state.walkthrough_step = 0

if "show_walkthrough" not in st.session_state:
    st.session_state.show_walkthrough = False

def start_walkthrough():
    st.session_state.show_walkthrough = True
    st.session_state.walkthrough_step = 1

def next_step():
    st.session_state.walkthrough_step += 1

def end_walkthrough():
    st.session_state.show_walkthrough = False
    st.session_state.walkthrough_step = 0

with st.sidebar:

    st.markdown("""<div style='text-align:center; padding:16px 8px 8px 8px;'>
<div style='font-size:42px;'>🏦</div>
<h2 style='color:#60a5fa; font-size:22px; margin:8px 0 4px 0; font-weight:800; letter-spacing:1px;'>CapFlow AI</h2>
<p style='color:#475569; font-size:11px; margin:0; letter-spacing:1px;'>CAPITAL MARKETS INTELLIGENCE</p>
<div style='margin-top:15px; padding:10px; border:1px solid #1e3a5f; border-radius:8px; background:#0d1526;'>
<p style='color:#60a5fa; font-size:10px; font-weight:700; margin:0;'>PORTFOLIO DEMO</p>
<p style='color:#94a3b8; font-size:12px; font-weight:600; margin:2px 0;'>Prakush Shende</p>
</div>
</div>""", unsafe_allow_html=True)

    st.markdown(
        "<hr style='border-color:#1e3a5f; margin:12px 0;'>",
        unsafe_allow_html=True
    )

    # Role Selection
    st.markdown(
        "<p style='color:#64748b; font-size:11px; "
        "text-transform:uppercase; letter-spacing:1px; "
        "margin-bottom:6px;'>Active Role</p>",
        unsafe_allow_html=True
    )

    role = st.selectbox(
        "Select Role",
        [
            "👤 Executive",
            "⚠️ Risk Officer",
            "⚙️ Operations Officer",
            "📋 Compliance"
        ],
        label_visibility="collapsed"
    )

    st.markdown(
        "<hr style='border-color:#1e3a5f; margin:12px 0;'>",
        unsafe_allow_html=True
    )

    # Simulation Controls
    st.markdown(
        "<p style='color:#64748b; font-size:11px; "
        "text-transform:uppercase; letter-spacing:1px; "
        "margin-bottom:6px;'>Simulation Controls</p>",
        unsafe_allow_html=True
    )

    num_txns = st.slider(
        "Transaction Volume",
        min_value=10,
        max_value=100,
        value=30,
        step=5
    )

    col_btn1, col_btn2 = st.columns(2)

    with col_btn1:
        generate_btn = st.button("🔄 Generate")

    with col_btn2:
        clear_btn = st.button("🗑️ Clear")

    st.markdown("---")
    if st.button("🚀 Start Guided Tour", use_container_width=True):
        start_walkthrough()

    if st.session_state.show_walkthrough:
        steps = [
            ("📊 Management", "High-level KPIs for CFOs and Executives."),
            ("🚨 Risk & Fraud", "Drill-down into AI-detected anomalies."),
            ("📥 Data Ingest", "Simulate SAP/SQL/Outlook connectivity."),
            ("🤖 AI Hub", "Governance with an Emergency Kill Switch."),
            ("🏛 GRC", "Regulatory lineage and audit trails."),
            ("📄 Docs & Glossary", "PRD, MVP, and 50+ industrial terms.")
        ]
        
        step_idx = st.session_state.walkthrough_step - 1
        if step_idx < len(steps):
            title, desc = steps[step_idx]
            st.success(f"**Step {st.session_state.walkthrough_step}: {title}**\n{desc}")
            if st.button("Next →", key="wt_next"):
                next_step()
                st.rerun()
        else:
            st.info("Tour Complete! Ready to lead.")
            if st.button("Finish", key="wt_finish"):
                end_walkthrough()
                st.rerun()

    # Handle generate
    if generate_btn:
        with st.spinner("Generating transactions..."):
            df_new = generate_transactions(num_txns)

            results = df_new.apply(
                calculate_risk, axis=1
            )
            df_new["Risk_Score"] = results.apply(
                lambda x: x[0]
            )
            df_new["Risk_Level"] = results.apply(
                lambda x: x[1]
            )
            df_new["Risk_Reason"] = results.apply(
                lambda x: x[2]
            )

            df_new = detect_anomalies(df_new)

            st.session_state.transactions = df_new
            st.session_state.generated = True
            st.session_state.total_generated += num_txns
            st.session_state.last_updated = (
                datetime.datetime.now().strftime(
                    "%H:%M:%S"
                )
            )

    # Handle clear
    if clear_btn:
        st.session_state.transactions = pd.DataFrame()
        st.session_state.generated = False
        st.session_state.total_generated = 0
        st.session_state.last_updated = None

    st.markdown(
        "<hr style='border-color:#1e3a5f; margin:12px 0;'>",
        unsafe_allow_html=True
    )

    # Live Summary
    if not st.session_state.transactions.empty:
        df_sidebar = st.session_state.transactions

        st.markdown(
            "<p style='color:#64748b; font-size:11px; "
            "text-transform:uppercase; letter-spacing:1px; "
            "margin-bottom:10px;'>Live Summary</p>",
            unsafe_allow_html=True
        )

        total_s = len(df_sidebar)
        critical_s = len(
            df_sidebar[
                df_sidebar["Risk_Level"] == "CRITICAL"
            ]
        )
        high_s = len(
            df_sidebar[
                df_sidebar["Risk_Level"] == "HIGH"
            ]
        )
        anomaly_s = len(
            df_sidebar[
                df_sidebar["Anomaly"] == "🔴 Anomaly"
            ]
        )
        failed_s = len(
            df_sidebar[
                df_sidebar["Status"] == "Failed"
            ]
        )

        metrics = [
            ("Transactions", total_s, "#60a5fa"),
            ("Critical Risk", critical_s, "#ef4444"),
            ("High Risk", high_s, "#f59e0b"),
            ("AI Anomalies", anomaly_s, "#8b5cf6"),
            ("Failed", failed_s, "#f43f5e")
        ]

        for label, val, color in metrics:
            st.markdown(f"""
            <div style='
                display:flex;
                justify-content:space-between;
                align-items:center;
                padding:8px 12px;
                background-color:#111827;
                border-radius:8px;
                margin-bottom:6px;
                border-left:3px solid {color};
            '>
                <span style='
                    color:#94a3b8;
                    font-size:12px;
                '>{label}</span>
                <span style='
                    color:{color};
                    font-weight:700;
                    font-size:14px;
                '>{val}</span>
            </div>
            """, unsafe_allow_html=True)

        if st.session_state.last_updated:
            st.markdown(f"""
            <p style='
                color:#334155;
                font-size:10px;
                text-align:center;
                margin-top:8px;
            '>Last updated: {st.session_state.last_updated}</p>
            """, unsafe_allow_html=True)

    # Footer
    st.markdown(
        "<hr style='border-color:#1e3a5f; margin:12px 0;'>",
        unsafe_allow_html=True
    )

    st.markdown("""
    <div style='text-align:center; padding:8px;'>
        <p style='color:#60a5fa; font-size:11px; font-weight:700; margin-bottom:8px;'>
            DEMO BY PRAKUSH SHENDE
        </p>
        <p style='color:#1e3a5f; font-size:10px; margin:2px 0;'>
            SME | BA | PO | AI PM
        </p>
        <p style='color:#1e3a5f; font-size:10px; margin:2px 0;'>
            ISO 20022 | RBI | SEBI | AML
        </p>
        <p style='color:#1e3a5f; font-size:10px; margin:2px 0;'>
            CapFlow AI v2.5 | 2026
        </p>
    </div>
    """, unsafe_allow_html=True)

# ================================================
# MAIN HEADER
# ================================================

st.markdown("""
<div class='main-header'>
    <div style='display:flex; justify-content:space-between; align-items:center;'>
        <div>
            <h1 style='
                color:#60a5fa;
                font-size:34px;
                margin:0 0 6px 0;
                font-weight:900;
                letter-spacing:1px;
            '>🏦 CapFlow AI</h1>
            <p style='
                color:#94a3b8;
                font-size:15px;
                margin:0 0 4px 0;
                font-weight:500;
            '>Capital Markets Payment Intelligence & Risk Command Center</p>
            <div style='margin-top:10px;'>
                <span style='
                    background:#1e3a5f;
                    color:#60a5fa;
                    padding:4px 12px;
                    border-radius:20px;
                    font-size:11px;
                    font-weight:600;
                    margin-right:6px;
                '>ISO 20022 Ready</span>
                <span style='
                    background:#064e3b;
                    color:#34d399;
                    padding:4px 12px;
                    border-radius:20px;
                    font-size:11px;
                    font-weight:600;
                    margin-right:6px;
                '>SEBI T+1 Compliant</span>
                <span style='
                    background:#3b1f5e;
                    color:#a78bfa;
                    padding:4px 12px;
                    border-radius:20px;
                    font-size:11px;
                    font-weight:600;
                    margin-right:6px;
                '>AI Powered</span>
                <span style='
                    background:#7c2d12;
                    color:#fb923c;
                    padding:4px 12px;
                    border-radius:20px;
                    font-size:11px;
                    font-weight:600;
                '>RBI Monitored</span>
            </div>
        </div>
        <div style='text-align:right;'>
            <p style='
                color:#1e3a5f;
                font-size:11px;
                margin:0;
            '>Real-Time | AI-Driven | Regulatory-Aware</p>
            <p style='color:#60a5fa; font-size:12px; font-weight:700; margin-top:4px;'>
                Demo by Prakush Shende
            </p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ================================================
# WELCOME STATE (No Data)
# ================================================

if st.session_state.transactions.empty:
    st.markdown("""<div class='welcome-container'>
<div style='font-size:72px; margin-bottom:20px;'>🏦</div>
<h2 style='color:#60a5fa; font-size:32px; margin:0 0 16px 0; font-weight:800;'>Welcome to CapFlow AI</h2>
<p style='color:#64748b; font-size:18px; margin:0 0 10px 0;'>Capital Markets Payment Intelligence Platform</p>
<p style='color:#475569; font-size:16px; margin:0 0 40px 0;'>Click Generate in the sidebar to begin real-time monitoring</p>
<div style='display:flex; justify-content:center; flex-wrap:wrap; gap:16px; margin-bottom:40px;'>
<div style='background:#0d1f3c; border:1px solid #1e40af; border-radius:12px; padding:20px 28px; width:200px;'>
<div style='font-size:32px;'>📊</div>
<p style='color:#60a5fa; font-weight:700; margin:10px 0 6px 0; font-size:15px;'>Executive Dashboard</p>
<p style='color:#475569; font-size:13px; margin:0;'>Strategic KPIs & insights</p>
</div>
<div style='background:#1a0d0d; border:1px solid #7f1d1d; border-radius:12px; padding:20px 28px; width:200px;'>
<div style='font-size:32px;'>🚨</div>
<p style='color:#fca5a5; font-weight:700; margin:10px 0 6px 0; font-size:15px;'>Risk Command Center</p>
<p style='color:#475569; font-size:13px; margin:0;'>Real-time risk monitoring</p>
</div>
<div style='background:#0d1a2e; border:1px solid #3b1f5e; border-radius:12px; padding:20px 28px; width:200px;'>
<div style='font-size:32px;'>🤖</div>
<p style='color:#a78bfa; font-weight:700; margin:10px 0 6px 0; font-size:15px;'>AI Intelligence</p>
<p style='color:#475569; font-size:13px; margin:0;'>Anomaly detection & XAI</p>
</div>
<div style='background:#0d1f1a; border:1px solid #065f46; border-radius:12px; padding:20px 28px; width:200px;'>
<div style='font-size:32px;'>🏛</div>
<p style='color:#34d399; font-weight:700; margin:10px 0 6px 0; font-size:15px;'>Regulatory Alerts</p>
<p style='color:#475569; font-size:13px; margin:0;'>RBI | SEBI | AML | FATCA</p>
</div>
</div>
<p style='color:#1e3a5f; font-size:14px;'>SME | Business Analyst | Product Owner | AI Product Manager</p>
</div>""", unsafe_allow_html=True)
    st.stop()

# ================================================
# LOAD DATA
# ================================================

df = st.session_state.transactions

# ================================================
# KPI METRICS ROW
# ================================================

total_txns = len(df)
total_value = df["Amount"].sum()
high_risk_count = len(
    df[df["Risk_Level"].isin(["CRITICAL", "HIGH"])]
)
critical_count = len(
    df[df["Risk_Level"] == "CRITICAL"]
)
settled_count = len(df[df["Status"] == "Settled"])
failed_count = len(df[df["Status"] == "Failed"])
settlement_pct = round(
    (settled_count / total_txns) * 100, 1
)
anomaly_count = len(
    df[df["Anomaly"] == "🔴 Anomaly"]
)
avg_risk = round(df["Risk_Score"].mean(), 1)

kpi_cols = st.columns(6)

kpis = [
    (
        f"{total_txns}",
        "Total Transactions",
        "#60a5fa",
        f"Vol: ${total_value/1e6:.1f}M"
    ),
    (
        f"${total_value/1e6:.1f}M",
        "Total Payment Value",
        "#34d399",
        "Under monitoring"
    ),
    (
        f"{critical_count}",
        "Critical Risk",
        "#ef4444",
        f"{high_risk_count} high risk total"
    ),
    (
        f"{settlement_pct}%",
        "Settlement Rate",
        "#10b981",
        f"{failed_count} failed"
    ),
    (
        f"{anomaly_count}",
        "AI Anomalies",
        "#a78bfa",
        "Isolation Forest"
    ),
    (
        f"{avg_risk}",
        "Avg Risk Score",
        "#f59e0b",
        "Scale: 0-100"
    )
]

for i, (val, label, color, sub) in enumerate(kpis):
    with kpi_cols[i]:
        st.markdown(f"""
        <div class='kpi-card'>
            <p class='kpi-value' style='color:{color};'>
                {val}
            </p>
            <p class='kpi-label'>{label}</p>
            <p class='kpi-sub'>{sub}</p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ================================================
# MAIN NAVIGATION TABS
# ================================================

tabs = st.tabs([
    "📊 Management Dashboard",
    "🚨 Risk & Fraud",
    "📥 Data Ingest Lab",
    "🤖 AI Intelligence Hub",
    "🏛 GRC & Compliance",
    "📄 Project Docs",
    "📖 Glossary & SOP"
])
(
    tab_exec,
    tab_risk,
    tab_ingest,
    tab_ai,
    tab_grc,
    tab_docs,
    tab_glossary
) = tabs

# ================================================
# TAB 1 — EXECUTIVE DASHBOARD
# ================================================

with tab_exec:
    st.markdown(
        "<div class='section-header'>"
        "📊 Executive Overview"
        "</div>",
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        fig_pie = px.pie(
            df,
            names="Type",
            values="Amount",
            title="Payment Distribution by Type",
            color_discrete_sequence=[
                "#1e40af", "#2563eb", "#3b82f6",
                "#60a5fa", "#93c5fd"
            ],
            hole=0.45
        )
        fig_pie.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#94a3b8",
            title_font_size=15,
            title_font_color="#60a5fa",
            legend=dict(
                font=dict(color="#94a3b8", size=11)
            )
        )
        fig_pie.update_traces(
            textinfo="percent+label",
            textfont_color="white"
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    with col2:
        status_data = df["Status"].value_counts().reset_index()
        status_data.columns = ["Status", "Count"]

        color_map = {
            "Settled": "#10b981",
            "Pending": "#f59e0b",
            "Failed": "#ef4444",
            "Processing": "#3b82f6"
        }

        fig_bar = px.bar(
            status_data,
            x="Status",
            y="Count",
            title="Transaction Status Distribution",
            color="Status",
            color_discrete_map=color_map,
            text="Count"
        )
        fig_bar.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#94a3b8",
            title_font_color="#60a5fa",
            showlegend=False
        )
        fig_bar.update_traces(
            textposition="outside",
            textfont_color="white"
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    col3, col4 = st.columns(2)

    with col3:
        fig_hist = px.histogram(
            df,
            x="Risk_Score",
            title="Risk Score Distribution",
            color_discrete_sequence=["#3b82f6"],
            nbins=20
        )
        fig_hist.add_vline(
            x=80,
            line_dash="dash",
            line_color="#ef4444",
            line_width=2,
            annotation_text="Critical (80)",
            annotation_font_color="#ef4444"
        )
        fig_hist.add_vline(
            x=60,
            line_dash="dash",
            line_color="#f59e0b",
            line_width=1.5,
            annotation_text="High (60)",
            annotation_font_color="#f59e0b"
        )
        fig_hist.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#94a3b8",
            title_font_color="#60a5fa"
        )
        st.plotly_chart(fig_hist, use_container_width=True)

    with col4:
        region_data = df.groupby(
            "Region"
        )["Risk_Score"].mean().reset_index()
        region_data.columns = ["Region", "Avg_Risk"]
        region_data = region_data.sort_values(
            "Avg_Risk", ascending=False
        )

        fig_region = px.bar(
            region_data,
            x="Region",
            y="Avg_Risk",
            title="Average Risk Score by Region",
            color="Avg_Risk",
            color_continuous_scale="RdYlGn_r",
            text=region_data["Avg_Risk"].round(1)
        )
        fig_region.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#94a3b8",
            title_font_color="#60a5fa",
            coloraxis_showscale=False
        )
        fig_region.update_traces(
            textposition="outside",
            textfont_color="white"
        )
        st.plotly_chart(
            fig_region, use_container_width=True
        )

    # Executive Insights
    st.markdown(
        "<div class='section-header'>"
        "💡 Executive Intelligence"
        "</div>",
        unsafe_allow_html=True
    )

    ins_col1, ins_col2, ins_col3 = st.columns(3)

    with ins_col1:
        top_region = df.groupby(
            "Region"
        )["Amount"].sum().idxmax()
        top_val = df.groupby(
            "Region"
        )["Amount"].sum().max()
        top_cp = df["Counterparty"].value_counts().idxmax()

        st.markdown(f"""
        <div class='insight-box'>
            <div class='insight-title'>
                🌍 Highest Volume Region
            </div>
            <div class='insight-text'>
                <b style='color:#60a5fa; font-size:16px;'>
                    {top_region}
                </b><br>
                Total Value: ${top_val:,.0f}<br>
                Requires strategic monitoring<br><br>
                Top Counterparty:<br>
                <b style='color:#60a5fa;'>{top_cp}</b>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with ins_col2:
        failed_val = df[
            df["Status"] == "Failed"
        ]["Amount"].sum()
        pending_val = df[
            df["Status"] == "Pending"
        ]["Amount"].sum()

        st.markdown(f"""
        <div class='insight-box'>
            <div class='insight-title'>
                ⚠️ Settlement Risk Exposure
            </div>
            <div class='insight-text'>
                Failed Transactions:
                <b style='color:#ef4444;'>
                    {failed_count}
                </b><br>
                Failed Value:
                <b style='color:#ef4444;'>
                    ${failed_val:,.0f}
                </b><br><br>
                Pending Value:
                <b style='color:#f59e0b;'>
                    ${pending_val:,.0f}
                </b><br>
                T+1 Deadline Risk: <b>ACTIVE</b>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with ins_col3:
        margin_calls = len(
            df[df["Type"] == "Margin Call"]
        )
        margin_val = df[
            df["Type"] == "Margin Call"
        ]["Amount"].sum()

        st.markdown(f"""
        <div class='insight-box'>
            <div class='insight-title'>
                📈 Margin Call Activity
            </div>
            <div class='insight-text'>
                Active Margin Calls:
                <b style='color:#f59e0b;'>
                    {margin_calls}
                </b><br>
                Total Exposure:
                <b style='color:#f59e0b;'>
                    ${margin_val:,.0f}
                </b><br><br>
                Market Volatility Signal:
                <b style='color:#ef4444;'>ELEVATED</b><br>
                Risk Team: <b>ALERTED</b>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Currency breakdown
    st.markdown(
        "<div class='section-header'>"
        "💱 Currency Exposure Analysis"
        "</div>",
        unsafe_allow_html=True
    )

    curr_data = df.groupby(
        "Currency"
    )["Amount"].sum().reset_index()
    curr_data.columns = ["Currency", "Total_Amount"]

    fig_curr = px.bar(
        curr_data,
        x="Currency",
        y="Total_Amount",
        title="Total Value by Currency",
        color="Currency",
        color_discrete_sequence=[
            "#3b82f6", "#10b981",
            "#f59e0b", "#ef4444", "#8b5cf6"
        ],
        text=curr_data["Total_Amount"].apply(
            lambda x: f"${x/1e6:.1f}M"
        )
    )
    fig_curr.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="#94a3b8",
        title_font_color="#60a5fa",
        showlegend=False
    )
    fig_curr.update_traces(
        textposition="outside",
        textfont_color="white"
    )
    st.plotly_chart(fig_curr, use_container_width=True)

# ================================================
# TAB 2 — RISK & FRAUD
# ================================================

with tab_risk:
    st.markdown("<div class='section-header'>🚨 Risk & Fraud Command Center</div>", unsafe_allow_html=True)
    
    # Risk summary cards
    risk_levels = ["CRITICAL", "HIGH", "MEDIUM", "LOW"]
    risk_colors_map = {"CRITICAL": "#ef4444", "HIGH": "#f59e0b", "MEDIUM": "#3b82f6", "LOW": "#10b981"}
    r_cols = st.columns(4)
    for i, level in enumerate(risk_levels):
        count = len(df[df["Risk_Level"] == level])
        val = df[df["Risk_Level"] == level]["Amount"].sum()
        color = risk_colors_map[level]
        with r_cols[i]:
            st.markdown(f"<div style='background:#0d1526; border:2px solid {color}; border-radius:12px; padding:18px; text-align:center;'><p style='font-size:32px; font-weight:900; color:{color}; margin:0;'>{count}</p><p style='font-size:13px; color:{color}; font-weight:700; margin:4px 0;'>{level}</p><p style='font-size:11px; color:#475569; margin:0;'>${val/1e6:.1f}M exposure</p></div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Filters & Data
    f_c1, f_c2 = st.columns(2)
    with f_c1:
        risk_filter = st.multiselect("Risk Level", risk_levels, default=["CRITICAL", "HIGH"])
    with f_c2:
        type_filter_risk = st.multiselect("Transaction Type", df["Type"].unique().tolist(), default=df["Type"].unique().tolist())
    
    filtered_risk = df[df["Risk_Level"].isin(risk_filter) & df["Type"].isin(type_filter_risk)]
    st.dataframe(filtered_risk.style.format({"Amount": "${:,.0f}"}), use_container_width=True, height=350)

# ================================================
# TAB 3 — DATA INGEST LAB
# ================================================

with tab_ingest:
    st.markdown("<div class='section-header'>📥 Data Ingest Lab — Connectivity Simulation</div>", unsafe_allow_html=True)
    ingest_col1, ingest_col2 = st.columns([1, 1])
    with ingest_col1:
        st.markdown("### 📄 Manual Upload (CSV/Excel)")
        uploaded_file = st.file_uploader("Upload Transaction File", type=["csv", "xlsx"])
        if uploaded_file:
            st.success(f"File '{uploaded_file.name}' verified.")
        st.markdown("---")
        st.markdown("### 📂 Enterprise Connectors (Mock)")
        if st.button("🔗 Connect to Microsoft Azure SQL", key="ingest_db"):
            st.success("Connected to instance: `capflow-prod-db-01`")
        if st.button("🔌 Integrate SAP S/4HANA Ledger", key="ingest_sap"):
            st.warning("Legacy System Detected: SAP S/4HANA (v2023)")

    with ingest_col2:
        st.markdown("### 📧 Microsoft 365 / SharePoint Ingestion")
        if st.button("📥 Scan Microsoft Outlook Attachments", key="ingest_mail"):
            st.success("Ingested: `margin_calls_india_q2.pdf` processed.")
        if st.button("📁 Sync SharePoint Shared Drive", key="ingest_share"):
            st.success("Data Lineage established for incoming streams.")

# ================================================
# TAB 4 — AI INTELLIGENCE HUB (Kill Switch)
# ================================================

with tab_ai:
    st.markdown("<div class='section-header'>🤖 AI Intelligence Hub & Governance</div>", unsafe_allow_html=True)
    st.markdown("### 🛡️ AI Governance & Kill Switch")
    col_ks1, col_ks2 = st.columns([3, 1])
    with col_ks1:
        if st.session_state.kill_switch_active:
            st.error("🚨 AI MODEL HALTED BY KILL SWITCH. No new anomalies will be processed.")
        else:
            st.info("AI Model Status: **OPERATIONAL** | Confidence: 94.2%")
    with col_ks2:
        if st.sidebar.button("💥 TRIGGER KILL SWITCH", type="primary", key="ks_trigger"):
            st.session_state.kill_switch_active = True
            add_audit_event("CRITICAL: AI Kill Switch engaged.")
            st.rerun()
        if st.sidebar.button("🔓 RESET MODEL", key="ks_reset"):
            st.session_state.kill_switch_active = False
            add_audit_event("INFO: AI Model re-engaged.")
            st.rerun()

    st.markdown("---")
    st.markdown("### 🔍 Explainable AI (XAI) & Fraud Mapping")
    anomaly_df = df[df["Anomaly"] == "🔴 Anomaly"]
    if not anomaly_df.empty:
        for _, row in anomaly_df.head(3).iterrows():
            st.markdown(f"<div class='anomaly-card'><b>🔴 {row['Txn_ID']}</b> | Fraud Risk: <span style='color:#ef4444;'>HIGH</span><br>Reason: {row['Risk_Reason']}<br><i style='font-size:11px; color:#94a3b8;'>Citation: SWIFT gpi Tracking ID {row['SWIFT_Ref']}</i></div>", unsafe_allow_html=True)

# ================================================
# TAB 5 — GRC & COMPLIANCE
# ================================================

with tab_grc:
    st.markdown("<div class='section-header'>🏛 GRC & Audit Compliance</div>", unsafe_allow_html=True)
    grc_cols = st.columns(2)
    with grc_cols[0]:
        st.markdown("### 🗺️ Data Lineage Map")
        st.markdown("```mermaid\ngraph LR\n  A[SAP/Mail/DB] --> B(CapFlow Ingest)\n  B --> C{AI Risk Engine}\n  C -- Anomaly --> D[Forensic Audit]\n  C -- Normal --> E[Downstream Reporting]\n  D --> F[Kill Switch Trigger]\n```", unsafe_allow_html=True)
        st.caption("Standard: BCBS 239 Compliant Lineage")
    with grc_cols[1]:
        st.markdown("### 📜 Audit Log")
        for log in st.session_state.audit_log[:10]:
            st.code(log)

# ================================================
# TAB 6 — PROJECT DOCUMENTATION
# ================================================

with tab_docs:
    st.markdown("<div class='section-header'>📄 Project Documentation</div>", unsafe_allow_html=True)
    doc_choice = st.selectbox("Select Document", ["MVP - Vision", "PRD - Requirements", "BRD - Business", "FRD - Functional", "IRD - Interface"])
    doc_map = {"MVP - Vision": "docs/MVP.md", "PRD - Requirements": "docs/PRD.md", "BRD - Business": "docs/BRD.md", "FRD - Functional": "docs/FRD.md", "IRD - Interface": "docs/IRD.md"}
    try:
        with open(doc_map[doc_choice], "r") as f:
            st.markdown(f.read())
    except:
        st.error("Document not found.")

# ================================================
# TAB 7 — GLOSSARY & SOP
# ================================================

with tab_glossary:
    st.markdown("<div class='section-header'>📖 Institutional Glossary & SOP</div>", unsafe_allow_html=True)
    glos_col1, glos_col2 = st.columns([2, 1])
    with glos_col1:
        st.markdown("### 📚 Industry Glossary")
        try:
            with open("docs/Glossary.md", "r") as f:
                st.markdown(f.read())
        except:
            st.markdown("Glossary content coming soon.")
    with glos_col2:
        st.markdown("### 📋 SOP")
        try:
            with open("docs/SOP.md", "r") as f:
                st.markdown(f.read())
        except:
            st.markdown("SOP content coming soon.")



# ================================================
# FOOTER
# ================================================

st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style='
    background:linear-gradient(
        135deg, #060d1a, #0d1526
    );
    border:1px solid #1e3a5f;
    border-radius:14px;
    padding:20px 32px;
    text-align:center;
'>
    <p style='
        color:#1e3a5f;
        font-size:13px;
        margin:0 0 4px 0;
        font-weight:600;
    '>
        🏦 CapFlow AI — Capital Markets Payment
        Intelligence & Risk Command Center
    </p>
    <p style='color:#1e3a5f; font-size:11px; margin:0;'>
        Subject Matter Expert | Business Analyst |
        Product Owner | AI Product Manager |
        ISO 20022 | RBI | SEBI | AML | FATCA |
        Isolation Forest | Explainable AI | Demo by Prakush Shende
    </p>
</div>
""", unsafe_allow_html=True)
