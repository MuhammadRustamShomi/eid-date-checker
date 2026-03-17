import streamlit as st
import pandas as pd
from datetime import datetime

# ──────────────────────────────────────────────────────────
# Page Configuration
# ──────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Eid Date Checker | عید تاریخ چیکر",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ──────────────────────────────────────────────────────────
# Custom CSS - Islamic Theme
# ──────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Poppins:wght@300;400;500;600;700;800&display=swap');

/* Hide Streamlit defaults */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
.stApp > header {display: none;}

/* Main background */
.stApp {
    background: linear-gradient(160deg, #0a1628 0%, #0f2035 30%, #132d4a 60%, #0d1f33 100%);
}

/* Star pattern overlay */
.stApp::before {
    content: '';
    position: fixed;
    top: 0; left: 0; right: 0; bottom: 0;
    background-image: radial-gradient(1px 1px at 10% 20%, rgba(201,168,76,0.15) 0%, transparent 100%),
                      radial-gradient(1px 1px at 30% 60%, rgba(201,168,76,0.1) 0%, transparent 100%),
                      radial-gradient(1px 1px at 50% 40%, rgba(201,168,76,0.12) 0%, transparent 100%),
                      radial-gradient(1px 1px at 70% 80%, rgba(201,168,76,0.08) 0%, transparent 100%),
                      radial-gradient(1px 1px at 90% 30%, rgba(201,168,76,0.1) 0%, transparent 100%);
    pointer-events: none;
    z-index: 0;
}

/* Hero header */
.hero-header {
    text-align: center;
    padding: 2rem 1rem 1rem;
    position: relative;
    z-index: 1;
}
.hero-header h1 {
    font-family: 'Amiri', serif;
    font-size: 2.6rem;
    background: linear-gradient(135deg, #f0d078 0%, #c9a84c 50%, #f5e6a3 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
    line-height: 1.3;
}
.hero-header .subtitle {
    font-family: 'Poppins', sans-serif;
    font-size: 1rem;
    color: #7a9cb8;
    font-weight: 300;
    margin-top: 0.3rem;
}
.hero-header .range {
    font-family: 'Poppins', sans-serif;
    font-size: 0.75rem;
    color: #4a6478;
    margin-top: 0.2rem;
}

/* Crescent divider */
.crescent-divider {
    text-align: center;
    font-size: 1.6rem;
    color: #c9a84c;
    margin: 0.5rem 0;
    opacity: 0.6;
}

/* Result card */
.result-card {
    background: linear-gradient(135deg, rgba(201,168,76,0.08) 0%, rgba(201,168,76,0.02) 100%);
    border: 1px solid rgba(201,168,76,0.25);
    border-radius: 20px;
    padding: 2rem 1.5rem;
    text-align: center;
    margin: 1rem auto;
    max-width: 550px;
    position: relative;
    overflow: hidden;
}
.result-card::before {
    content: '';
    position: absolute;
    top: -2px; left: -2px; right: -2px; bottom: -2px;
    background: linear-gradient(135deg, rgba(201,168,76,0.3), transparent, rgba(201,168,76,0.15));
    border-radius: 21px;
    z-index: -1;
}
.result-card .eid-type {
    font-family: 'Poppins', sans-serif;
    font-size: 0.85rem;
    color: #8eafc8;
    font-weight: 300;
    letter-spacing: 1px;
    text-transform: uppercase;
}
.result-card .hijri-year {
    font-family: 'Poppins', sans-serif;
    font-size: 3.2rem;
    font-weight: 800;
    background: linear-gradient(135deg, #f0d078, #c9a84c);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1.1;
    margin: 0.3rem 0;
}
.result-card .greg-date {
    font-family: 'Poppins', sans-serif;
    font-size: 1.5rem;
    color: #e0d4c0;
    font-weight: 300;
    margin: 0.4rem 0 0.8rem;
}
.result-card .day-badge {
    display: inline-block;
    padding: 0.6rem 1.5rem;
    border-radius: 12px;
    font-family: 'Poppins', sans-serif;
    font-size: 1.1rem;
    font-weight: 600;
}
.result-card .day-urdu {
    font-family: 'Amiri', serif;
    font-size: 1.3rem;
    margin-left: 0.5rem;
}
.result-card .note {
    font-family: 'Poppins', sans-serif;
    font-size: 0.7rem;
    color: #c9a84c;
    margin-top: 0.8rem;
    opacity: 0.7;
}
.this-year-badge {
    display: inline-block;
    background: linear-gradient(135deg, #c9a84c, #e8c44e);
    color: #0a1628;
    font-family: 'Poppins', sans-serif;
    font-size: 0.65rem;
    font-weight: 700;
    padding: 0.2rem 0.7rem;
    border-radius: 20px;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-bottom: 0.5rem;
}

/* Table styling */
.eid-table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    font-family: 'Poppins', sans-serif;
    margin-top: 0.5rem;
}
.eid-table thead th {
    background: rgba(201,168,76,0.1);
    color: #c9a84c;
    font-size: 0.75rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    padding: 0.8rem 0.6rem;
    border-bottom: 1px solid rgba(201,168,76,0.15);
    text-align: left;
}
.eid-table tbody tr {
    transition: background 0.15s ease;
}
.eid-table tbody tr:hover {
    background: rgba(255,255,255,0.04);
}
.eid-table tbody tr.current-year {
    background: rgba(201,168,76,0.1);
}
.eid-table tbody td {
    padding: 0.6rem;
    border-bottom: 1px solid rgba(255,255,255,0.03);
    font-size: 0.85rem;
    color: #a0b8cc;
}
.eid-table tbody td.hijri-col {
    font-weight: 600;
    color: #d4c8a8;
}
.eid-table .day-dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    margin-right: 6px;
    vertical-align: middle;
}

/* Selectbox / input styling overrides */
div[data-baseweb="select"] {
    background: rgba(0,0,0,0.3) !important;
    border-color: rgba(201,168,76,0.2) !important;
}
.stSelectbox label, .stNumberInput label, .stRadio label {
    color: #8eafc8 !important;
    font-family: 'Poppins', sans-serif !important;
    font-weight: 400 !important;
}
.stRadio > div {
    gap: 0.5rem;
}

/* Metric / info boxes */
.info-box {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
    font-family: 'Poppins', sans-serif;
}
.info-box .label {
    font-size: 0.7rem;
    color: #5d7a94;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 0.3rem;
}
.info-box .value {
    font-size: 1.4rem;
    font-weight: 700;
    color: #e0d4c0;
}

/* Footer */
.footer {
    text-align: center;
    padding: 2rem 1rem;
    font-family: 'Poppins', sans-serif;
    font-size: 0.75rem;
    color: #3d5568;
}
.footer a {
    color: #c9a84c;
    text-decoration: none;
}

/* Tab styling */
.stTabs [data-baseweb="tab-list"] {
    gap: 0.5rem;
    justify-content: center;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'Poppins', sans-serif !important;
    font-weight: 500;
    color: #7a9cb8;
    background: rgba(255,255,255,0.03);
    border-radius: 10px;
    padding: 0.5rem 1.5rem;
}
.stTabs [aria-selected="true"] {
    color: #f0d078 !important;
    background: rgba(201,168,76,0.1) !important;
    border-bottom-color: #c9a84c !important;
}
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────
# Data: Eid ul-Fitr (Pakistan observed dates)
# ──────────────────────────────────────────────────────────
eid_fitr_data = [
    {"hijri": 1401, "gregorian": 1981, "date": "Aug 1", "day": "Saturday"},
    {"hijri": 1402, "gregorian": 1982, "date": "Jul 22", "day": "Thursday"},
    {"hijri": 1403, "gregorian": 1983, "date": "Jul 12", "day": "Tuesday"},
    {"hijri": 1404, "gregorian": 1984, "date": "Jul 1", "day": "Sunday"},
    {"hijri": 1405, "gregorian": 1985, "date": "Jun 20", "day": "Thursday"},
    {"hijri": 1406, "gregorian": 1986, "date": "Jun 9", "day": "Monday"},
    {"hijri": 1407, "gregorian": 1987, "date": "May 29", "day": "Friday"},
    {"hijri": 1408, "gregorian": 1988, "date": "May 17", "day": "Tuesday"},
    {"hijri": 1409, "gregorian": 1989, "date": "May 7", "day": "Sunday"},
    {"hijri": 1410, "gregorian": 1990, "date": "Apr 27", "day": "Friday"},
    {"hijri": 1411, "gregorian": 1991, "date": "Apr 16", "day": "Tuesday"},
    {"hijri": 1412, "gregorian": 1992, "date": "Apr 5", "day": "Sunday"},
    {"hijri": 1413, "gregorian": 1993, "date": "Mar 25", "day": "Thursday"},
    {"hijri": 1414, "gregorian": 1994, "date": "Mar 14", "day": "Monday"},
    {"hijri": 1415, "gregorian": 1995, "date": "Mar 3", "day": "Friday"},
    {"hijri": 1416, "gregorian": 1996, "date": "Feb 20", "day": "Tuesday"},
    {"hijri": 1417, "gregorian": 1997, "date": "Feb 9", "day": "Sunday"},
    {"hijri": 1418, "gregorian": 1998, "date": "Jan 30", "day": "Friday"},
    {"hijri": 1419, "gregorian": 1999, "date": "Jan 19", "day": "Tuesday"},
    {"hijri": 1420, "gregorian": 2000, "date": "Jan 8", "day": "Saturday"},
    {"hijri": 1421, "gregorian": 2000, "date": "Dec 27", "day": "Wednesday"},
    {"hijri": 1422, "gregorian": 2001, "date": "Dec 16", "day": "Sunday"},
    {"hijri": 1423, "gregorian": 2002, "date": "Dec 5", "day": "Thursday"},
    {"hijri": 1424, "gregorian": 2003, "date": "Nov 25", "day": "Tuesday"},
    {"hijri": 1425, "gregorian": 2004, "date": "Nov 14", "day": "Sunday"},
    {"hijri": 1426, "gregorian": 2005, "date": "Nov 3", "day": "Thursday"},
    {"hijri": 1427, "gregorian": 2006, "date": "Oct 24", "day": "Tuesday"},
    {"hijri": 1428, "gregorian": 2007, "date": "Oct 13", "day": "Saturday"},
    {"hijri": 1429, "gregorian": 2008, "date": "Oct 1", "day": "Wednesday"},
    {"hijri": 1430, "gregorian": 2009, "date": "Sep 21", "day": "Monday"},
    {"hijri": 1431, "gregorian": 2010, "date": "Sep 10", "day": "Friday"},
    {"hijri": 1432, "gregorian": 2011, "date": "Aug 31", "day": "Wednesday"},
    {"hijri": 1433, "gregorian": 2012, "date": "Aug 19", "day": "Sunday"},
    {"hijri": 1434, "gregorian": 2013, "date": "Aug 8", "day": "Thursday"},
    {"hijri": 1435, "gregorian": 2014, "date": "Jul 29", "day": "Tuesday"},
    {"hijri": 1436, "gregorian": 2015, "date": "Jul 18", "day": "Saturday"},
    {"hijri": 1437, "gregorian": 2016, "date": "Jul 6", "day": "Wednesday"},
    {"hijri": 1438, "gregorian": 2017, "date": "Jun 26", "day": "Monday"},
    {"hijri": 1439, "gregorian": 2018, "date": "Jun 15", "day": "Friday"},
    {"hijri": 1440, "gregorian": 2019, "date": "Jun 5", "day": "Wednesday"},
    {"hijri": 1441, "gregorian": 2020, "date": "May 24", "day": "Sunday"},
    {"hijri": 1442, "gregorian": 2021, "date": "May 13", "day": "Thursday"},
    {"hijri": 1443, "gregorian": 2022, "date": "May 2", "day": "Monday"},
    {"hijri": 1444, "gregorian": 2023, "date": "Apr 22", "day": "Saturday"},
    {"hijri": 1445, "gregorian": 2024, "date": "Apr 10", "day": "Wednesday"},
    {"hijri": 1446, "gregorian": 2025, "date": "Mar 31", "day": "Monday"},
    {"hijri": 1447, "gregorian": 2026, "date": "Mar 21", "day": "Saturday"},
    {"hijri": 1448, "gregorian": 2027, "date": "Mar 10", "day": "Wednesday"},
    {"hijri": 1449, "gregorian": 2028, "date": "Feb 27", "day": "Sunday"},
    {"hijri": 1450, "gregorian": 2029, "date": "Feb 15", "day": "Thursday"},
]

# ──────────────────────────────────────────────────────────
# Data: Eid ul-Adha (Pakistan observed dates)
# ──────────────────────────────────────────────────────────
eid_adha_data = [
    {"hijri": 1401, "gregorian": 1981, "date": "Oct 8", "day": "Thursday"},
    {"hijri": 1402, "gregorian": 1982, "date": "Sep 27", "day": "Monday"},
    {"hijri": 1403, "gregorian": 1983, "date": "Sep 17", "day": "Saturday"},
    {"hijri": 1404, "gregorian": 1984, "date": "Sep 5", "day": "Wednesday"},
    {"hijri": 1405, "gregorian": 1985, "date": "Aug 25", "day": "Sunday"},
    {"hijri": 1406, "gregorian": 1986, "date": "Aug 14", "day": "Thursday"},
    {"hijri": 1407, "gregorian": 1987, "date": "Aug 4", "day": "Tuesday"},
    {"hijri": 1408, "gregorian": 1988, "date": "Jul 23", "day": "Saturday"},
    {"hijri": 1409, "gregorian": 1989, "date": "Jul 13", "day": "Thursday"},
    {"hijri": 1410, "gregorian": 1990, "date": "Jul 3", "day": "Tuesday"},
    {"hijri": 1411, "gregorian": 1991, "date": "Jun 22", "day": "Saturday"},
    {"hijri": 1412, "gregorian": 1992, "date": "Jun 11", "day": "Thursday"},
    {"hijri": 1413, "gregorian": 1993, "date": "Jun 1", "day": "Tuesday"},
    {"hijri": 1414, "gregorian": 1994, "date": "May 21", "day": "Saturday"},
    {"hijri": 1415, "gregorian": 1995, "date": "May 10", "day": "Wednesday"},
    {"hijri": 1416, "gregorian": 1996, "date": "Apr 28", "day": "Sunday"},
    {"hijri": 1417, "gregorian": 1997, "date": "Apr 18", "day": "Friday"},
    {"hijri": 1418, "gregorian": 1998, "date": "Apr 8", "day": "Wednesday"},
    {"hijri": 1419, "gregorian": 1999, "date": "Mar 28", "day": "Sunday"},
    {"hijri": 1420, "gregorian": 2000, "date": "Mar 16", "day": "Thursday"},
    {"hijri": 1421, "gregorian": 2001, "date": "Mar 5", "day": "Monday"},
    {"hijri": 1422, "gregorian": 2002, "date": "Feb 22", "day": "Friday"},
    {"hijri": 1423, "gregorian": 2003, "date": "Feb 12", "day": "Wednesday"},
    {"hijri": 1424, "gregorian": 2004, "date": "Feb 1", "day": "Sunday"},
    {"hijri": 1425, "gregorian": 2005, "date": "Jan 21", "day": "Friday"},
    {"hijri": 1426, "gregorian": 2006, "date": "Jan 10", "day": "Tuesday"},
    {"hijri": 1427, "gregorian": 2006, "date": "Dec 31", "day": "Sunday"},
    {"hijri": 1428, "gregorian": 2007, "date": "Dec 20", "day": "Thursday"},
    {"hijri": 1429, "gregorian": 2008, "date": "Dec 9", "day": "Tuesday"},
    {"hijri": 1430, "gregorian": 2009, "date": "Nov 28", "day": "Saturday"},
    {"hijri": 1431, "gregorian": 2010, "date": "Nov 17", "day": "Wednesday"},
    {"hijri": 1432, "gregorian": 2011, "date": "Nov 7", "day": "Monday"},
    {"hijri": 1433, "gregorian": 2012, "date": "Oct 27", "day": "Saturday"},
    {"hijri": 1434, "gregorian": 2013, "date": "Oct 16", "day": "Wednesday"},
    {"hijri": 1435, "gregorian": 2014, "date": "Oct 6", "day": "Monday"},
    {"hijri": 1436, "gregorian": 2015, "date": "Sep 25", "day": "Friday"},
    {"hijri": 1437, "gregorian": 2016, "date": "Sep 13", "day": "Tuesday"},
    {"hijri": 1438, "gregorian": 2017, "date": "Sep 2", "day": "Saturday"},
    {"hijri": 1439, "gregorian": 2018, "date": "Aug 22", "day": "Wednesday"},
    {"hijri": 1440, "gregorian": 2019, "date": "Aug 12", "day": "Monday"},
    {"hijri": 1441, "gregorian": 2020, "date": "Jul 31", "day": "Friday"},
    {"hijri": 1442, "gregorian": 2021, "date": "Jul 21", "day": "Wednesday"},
    {"hijri": 1443, "gregorian": 2022, "date": "Jul 10", "day": "Sunday"},
    {"hijri": 1444, "gregorian": 2023, "date": "Jun 29", "day": "Thursday"},
    {"hijri": 1445, "gregorian": 2024, "date": "Jun 17", "day": "Monday"},
    {"hijri": 1446, "gregorian": 2025, "date": "Jun 7", "day": "Saturday"},
    {"hijri": 1447, "gregorian": 2026, "date": "May 27", "day": "Wednesday"},
    {"hijri": 1448, "gregorian": 2027, "date": "May 17", "day": "Monday"},
    {"hijri": 1449, "gregorian": 2028, "date": "May 5", "day": "Friday"},
    {"hijri": 1450, "gregorian": 2029, "date": "Apr 24", "day": "Tuesday"},
]

# ──────────────────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────────────────
CURRENT_HIJRI = 1447

DAY_URDU = {
    "Saturday": "ہفتہ", "Sunday": "اتوار", "Monday": "پیر",
    "Tuesday": "منگل", "Wednesday": "بدھ", "Thursday": "جمعرات",
    "Friday": "جمعہ",
}

DAY_COLORS = {
    "Saturday": "#2dd4bf", "Sunday": "#f472b6", "Monday": "#60a5fa",
    "Tuesday": "#a78bfa", "Wednesday": "#4ade80", "Thursday": "#fbbf24",
    "Friday": "#34d399",
}

MONTH_URDU = {
    "Jan": "جنوری", "Feb": "فروری", "Mar": "مارچ", "Apr": "اپریل",
    "May": "مئی", "Jun": "جون", "Jul": "جولائی", "Aug": "اگست",
    "Sep": "ستمبر", "Oct": "اکتوبر", "Nov": "نومبر", "Dec": "دسمبر",
}


def render_result_card(entry, eid_type="Eid ul-Fitr", emoji="🌙"):
    """Render a beautiful result card."""
    is_current = entry["hijri"] == CURRENT_HIJRI
    day_color = DAY_COLORS.get(entry["day"], "#c9a84c")
    day_urdu = DAY_URDU.get(entry["day"], "")
    month_short = entry["date"].split(" ")[0]
    month_urdu = MONTH_URDU.get(month_short, "")

    badge_html = ""
    if is_current:
        badge_html = '<div class="this-year-badge">✨ This Year / اس سال</div>'

    note = ""
    if entry["gregorian"] > 2026 or (entry["gregorian"] == 2026 and eid_type == "Eid ul-Adha"):
        note = '<div class="note">⚠️ Expected Date — Subject to Official Moon Sighting</div>'
    elif entry["gregorian"] < 2026:
        note = '<div class="note">📜 Historical Record</div>'

    html = f"""
    <div class="result-card">
        {badge_html}
        <div class="eid-type">{emoji} {eid_type} · {"1 شوال" if "Fitr" in eid_type else "10 ذوالحجہ"}</div>
        <div class="hijri-year">{entry['hijri']} AH</div>
        <div class="greg-date">{entry['date']}, {entry['gregorian']}</div>
        <div class="day-badge" style="background: {day_color}15; border: 1.5px solid {day_color}50; color: {day_color};">
            {entry['day']} <span class="day-urdu">{day_urdu}</span>
        </div>
        {note}
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)


def render_table(data, highlight_hijri=None):
    """Render a styled table."""
    rows_html = ""
    for entry in data:
        day_color = DAY_COLORS.get(entry["day"], "#aaa")
        row_class = "current-year" if entry["hijri"] == CURRENT_HIJRI else ""
        hijri_extra = ""
        if entry["hijri"] == CURRENT_HIJRI:
            hijri_extra = ' style="color: #f0d078; font-weight: 700;"'

        rows_html += f"""
        <tr class="{row_class}">
            <td class="hijri-col"{hijri_extra}>{entry['hijri']}</td>
            <td>{entry['gregorian']}</td>
            <td>{entry['date']}</td>
            <td><span class="day-dot" style="background:{day_color};"></span>{entry['day']}</td>
            <td style="font-family: 'Amiri', serif; font-size: 0.95rem; color: #8a9fac;">{DAY_URDU.get(entry['day'], '')}</td>
        </tr>
        """

    html = f"""
    <div style="max-height: 500px; overflow-y: auto; border-radius: 14px; border: 1px solid rgba(255,255,255,0.06); background: rgba(255,255,255,0.02);">
    <table class="eid-table">
        <thead>
            <tr>
                <th>Hijri (ہجری)</th>
                <th>Gregorian (عیسوی)</th>
                <th>Date (تاریخ)</th>
                <th>Day</th>
                <th>دن</th>
            </tr>
        </thead>
        <tbody>
            {rows_html}
        </tbody>
    </table>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────
# Header
# ──────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-header">
    <h1>🌙 عید تاریخ چیکر 🌙</h1>
    <div class="subtitle">Eid Date Checker — Pakistan & India</div>
    <div class="range">Based on the Verified 100-Year Lunar Calendar · 1401 AH – 1450 AH (1981 – 2029)</div>
</div>
<div class="crescent-divider">☪ ✦ ☪</div>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────
# Tabs: Eid ul-Fitr | Eid ul-Adha | Compare Both
# ──────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["🌙 Eid ul-Fitr (عید الفطر)", "🐪 Eid ul-Adha (عید الاضحیٰ)", "📊 Compare Both Eids"])

# ──────────────────── TAB 1: Eid ul-Fitr ────────────────────
with tab1:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        search_type_f = st.radio(
            "Search by / تلاش کریں",
            ["Hijri Year (ہجری سال)", "Gregorian Year (عیسوی سال)"],
            horizontal=True,
            key="fitr_search_type",
        )

        if "ہجری" in search_type_f:
            year_f = st.number_input(
                "Enter Hijri Year (1401–1450)",
                min_value=1401, max_value=1450, value=CURRENT_HIJRI,
                key="fitr_hijri",
            )
            result_f = next((e for e in eid_fitr_data if e["hijri"] == year_f), None)
        else:
            year_f = st.number_input(
                "Enter Gregorian Year (1981–2029)",
                min_value=1981, max_value=2029, value=2026,
                key="fitr_greg",
            )
            result_f = next((e for e in eid_fitr_data if e["gregorian"] == year_f), None)

        if result_f:
            render_result_card(result_f, "Eid ul-Fitr", "🌙")
        else:
            st.warning("No data found for this year. Try a different year.")

    st.markdown("---")
    with st.expander(f"📋 View Full Eid ul-Fitr Calendar ({len(eid_fitr_data)} years)", expanded=False):
        render_table(eid_fitr_data)


# ──────────────────── TAB 2: Eid ul-Adha ────────────────────
with tab2:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        search_type_a = st.radio(
            "Search by / تلاش کریں",
            ["Hijri Year (ہجری سال)", "Gregorian Year (عیسوی سال)"],
            horizontal=True,
            key="adha_search_type",
        )

        if "ہجری" in search_type_a:
            year_a = st.number_input(
                "Enter Hijri Year (1401–1450)",
                min_value=1401, max_value=1450, value=CURRENT_HIJRI,
                key="adha_hijri",
            )
            result_a = next((e for e in eid_adha_data if e["hijri"] == year_a), None)
        else:
            year_a = st.number_input(
                "Enter Gregorian Year (1981–2029)",
                min_value=1981, max_value=2029, value=2026,
                key="adha_greg",
            )
            result_a = next((e for e in eid_adha_data if e["gregorian"] == year_a), None)

        if result_a:
            render_result_card(result_a, "Eid ul-Adha", "🐪")
        else:
            st.warning("No data found for this year. Try a different year.")

    st.markdown("---")
    with st.expander(f"📋 View Full Eid ul-Adha Calendar ({len(eid_adha_data)} years)", expanded=False):
        render_table(eid_adha_data)


# ──────────────────── TAB 3: Compare Both ────────────────────
with tab3:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        compare_year = st.number_input(
            "Enter Hijri Year to Compare (1401–1450)",
            min_value=1401, max_value=1450, value=CURRENT_HIJRI,
            key="compare_hijri",
        )

    fitr_entry = next((e for e in eid_fitr_data if e["hijri"] == compare_year), None)
    adha_entry = next((e for e in eid_adha_data if e["hijri"] == compare_year), None)

    if fitr_entry and adha_entry:
        col_a, col_b = st.columns(2)
        with col_a:
            render_result_card(fitr_entry, "Eid ul-Fitr", "🌙")
        with col_b:
            render_result_card(adha_entry, "Eid ul-Adha", "🐪")

        # Stats row
        st.markdown("<br>", unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(f"""
            <div class="info-box">
                <div class="label">Hijri Year / ہجری سال</div>
                <div class="value" style="color: #f0d078;">{compare_year} AH</div>
            </div>
            """, unsafe_allow_html=True)
        with c2:
            st.markdown(f"""
            <div class="info-box">
                <div class="label">Eid ul-Fitr Day</div>
                <div class="value" style="color: {DAY_COLORS.get(fitr_entry['day'], '#fff')};">{fitr_entry['day']}</div>
            </div>
            """, unsafe_allow_html=True)
        with c3:
            st.markdown(f"""
            <div class="info-box">
                <div class="label">Eid ul-Adha Day</div>
                <div class="value" style="color: {DAY_COLORS.get(adha_entry['day'], '#fff')};">{adha_entry['day']}</div>
            </div>
            """, unsafe_allow_html=True)

    # Full comparison table
    st.markdown("---")
    with st.expander("📋 Full Comparison Table — Both Eids", expanded=False):
        comparison_rows = ""
        for i in range(len(eid_fitr_data)):
            f = eid_fitr_data[i]
            a = eid_adha_data[i] if i < len(eid_adha_data) else None
            row_class = "current-year" if f["hijri"] == CURRENT_HIJRI else ""
            fc = DAY_COLORS.get(f["day"], "#aaa")
            ac = DAY_COLORS.get(a["day"], "#aaa") if a else "#aaa"

            comparison_rows += f"""
            <tr class="{row_class}">
                <td class="hijri-col">{f['hijri']}</td>
                <td>{f['date']}, {f['gregorian']}</td>
                <td><span class="day-dot" style="background:{fc};"></span>{f['day']}</td>
                <td>{a['date'] + ', ' + str(a['gregorian']) if a else 'N/A'}</td>
                <td><span class="day-dot" style="background:{ac};"></span>{a['day'] if a else 'N/A'}</td>
            </tr>
            """

        st.markdown(f"""
        <div style="max-height: 500px; overflow-y: auto; border-radius: 14px; border: 1px solid rgba(255,255,255,0.06); background: rgba(255,255,255,0.02);">
        <table class="eid-table">
            <thead>
                <tr>
                    <th>Hijri</th>
                    <th>Eid ul-Fitr Date</th>
                    <th>Day</th>
                    <th>Eid ul-Adha Date</th>
                    <th>Day</th>
                </tr>
            </thead>
            <tbody>
                {comparison_rows}
            </tbody>
        </table>
        </div>
        """, unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────
# Footer
# ──────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    <div style="margin-bottom: 0.5rem;">☪ All future dates are subject to official moon sighting by Ruet-e-Hilal Committee</div>
    <div>Built with 💛 by <a href="https://aibytec.com" target="_blank">AI By Tech Academy (AiBytec)</a></div>
    <div style="margin-top: 0.3rem; font-size: 0.65rem;">Data: Verified 100-Year Lunar Calendar for Pakistan & India (1401–1500 AH)</div>
</div>
""", unsafe_allow_html=True)
