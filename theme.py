"""CareerPulse AI shared visual system."""
import streamlit as st

COLORS = {
    "navy": "#17243A", "violet": "#6558D3", "violet_dark": "#5145B5",
    "ivory": "#F6F5F1", "lavender": "#E9E7F8", "teal": "#21A895",
    "amber": "#E6A34B", "coral": "#D96C79", "muted": "#687386",
    "border": "#E9E8E4", "white": "#FFFFFF",
}


def apply_theme() -> None:
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Inter:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
    html, body, [class*="css"] { font-family: Inter, sans-serif; color: #17243A; }
    .stApp { background: #F6F5F1; }
    h1,h2,h3,h4 { font-family: Manrope, sans-serif !important; color: #17243A; letter-spacing: -.45px; }
    [data-testid="stMainBlockContainer"] { max-width: 1440px; padding-top: 2rem; padding-bottom: 3rem; }
    [data-testid="stSidebar"] { background: #17243A; border-right: 1px solid #293950; }
    [data-testid="stSidebar"] * { color: #E9EDF5; }
    [data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3 { color: #FFFFFF !important; }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: #B5C0D2; }
    .stButton>button,.stDownloadButton>button { background:#6558D3; color:white; border:1px solid #6558D3; border-radius:10px; font-weight:600; transition:.18s ease; }
    .stButton>button:hover,.stDownloadButton>button:hover { background:#5145B5; border-color:#5145B5; color:white; transform:translateY(-1px); }
    .stTextInput input,.stTextArea textarea,.stNumberInput input,.stDateInput input { border-radius:10px; background:white; border-color:#E9E8E4; }
    [data-testid="stMetric"] { background:white; border:1px solid #E9E8E4; border-radius:14px; padding:16px 18px; box-shadow:0 4px 14px rgba(23,36,58,.035); }
    [data-testid="stMetricValue"] { font-family:'DM Mono',monospace; color:#17243A; }
    [data-testid="stDataFrame"] { border:1px solid #E9E8E4; border-radius:12px; overflow:hidden; }
    [data-testid="stExpander"] { background:white; border:1px solid #E9E8E4; border-radius:12px; }
    .cp-eyebrow { color:#6558D3; font-size:11px; font-weight:700; letter-spacing:1.6px; text-transform:uppercase; }
    .cp-card { background:white; border:1px solid #E9E8E4; border-radius:16px; padding:20px; box-shadow:0 4px 16px rgba(23,36,58,.035); }
    .cp-muted { color:#687386; font-size:13px; }
    .cp-number { font-family:'DM Mono',monospace; font-size:28px; font-weight:500; color:#17243A; }
    footer { visibility:hidden; }
    </style>
    """, unsafe_allow_html=True)
