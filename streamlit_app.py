#!/usr/bin/env python3
"""
Bike Drawer — Streamlit + Plotly web app.

A web-based tool for comparing road-bike frame geometries side by side.
"""

import math
import streamlit as st
import plotly.graph_objects as go
import numpy as np
from bike_database import get_bike_names, get_sizes, get_geometry

# ---------------------------------------------------------------------------
# Page config & custom CSS
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Bike Drawer — Geometry Comparator",
    page_icon="🚴",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Premium dark theme styling
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

/* Global */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Main header */
.main-header {
    background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    padding: 2rem 2.5rem;
    border-radius: 16px;
    margin-bottom: 1.5rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    border: 1px solid rgba(255, 255, 255, 0.08);
}
.main-header h1 {
    color: #ffffff;
    font-weight: 700;
    font-size: 2rem;
    margin: 0;
    letter-spacing: -0.5px;
}
.main-header p {
    color: rgba(255, 255, 255, 0.65);
    font-size: 1rem;
    margin: 0.3rem 0 0 0;
    font-weight: 300;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
}
section[data-testid="stSidebar"] .stMarkdown h2,
section[data-testid="stSidebar"] .stMarkdown h3 {
    color: #e0e0ff;
}

/* Bike card in the sidebar */
.bike-card {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 12px;
    padding: 1rem;
    margin: 0.5rem 0;
    backdrop-filter: blur(10px);
}
.bike-card h4 {
    color: #a78bfa;
    margin: 0 0 0.5rem 0;
    font-weight: 600;
}

/* Metric cards */
.metric-row {
    display: flex;
    gap: 0.75rem;
    flex-wrap: wrap;
    margin-bottom: 1rem;
}
.metric-card {
    flex: 1;
    min-width: 120px;
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.1), rgba(139, 92, 246, 0.08));
    border: 1px solid rgba(139, 92, 246, 0.2);
    border-radius: 10px;
    padding: 0.75rem 1rem;
    text-align: center;
}
.metric-card .label {
    font-size: 0.7rem;
    color: rgba(255, 255, 255, 0.5);
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 0.25rem;
}
.metric-card .value {
    font-size: 1.15rem;
    font-weight: 600;
    color: #c4b5fd;
}

/* Buttons */
div.stButton > button {
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    padding: 0.6rem 1.5rem;
    transition: all 0.3s ease;
    width: 100%;
}
div.stButton > button:hover {
    box-shadow: 0 4px 20px rgba(99, 102, 241, 0.4);
    transform: translateY(-1px);
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Colour palette
# ---------------------------------------------------------------------------
COLORS = [
    "#e6194b", "#3cb44b", "#4363d8", "#f58231", "#911eb4",
    "#42d4f4", "#f032e6", "#bfef45", "#fabed4", "#469990",
    "#dcbeff", "#9A6324", "#800000", "#aaffc3", "#808000",
]

# ---------------------------------------------------------------------------
# Session state helpers
# ---------------------------------------------------------------------------
if "bikes" not in st.session_state:
    st.session_state.bikes = []          # list of dicts with geometry + style
if "color_idx" not in st.session_state:
    st.session_state.color_idx = 0


def next_color():
    c = COLORS[st.session_state.color_idx % len(COLORS)]
    st.session_state.color_idx += 1
    return c


# ---------------------------------------------------------------------------
# Geometry → Plotly traces
# ---------------------------------------------------------------------------
def make_circle(cx, cy, r, n=80):
    """Return x, y arrays for a circle centred at (cx, cy) with radius r."""
    t = np.linspace(0, 2 * np.pi, n)
    return cx + r * np.cos(t), cy + r * np.sin(t)


def bike_traces(geo, color, name):
    """Return a list of Plotly traces for one bike frame."""
    chainstay_len = geo["chainstay_len"]
    seat_tube_len = geo["seat_tube_len"]
    seat_tube_angle = geo["seat_tube_angle"]
    reach = geo["reach"]
    stack = geo["stack"]
    wheelbase = geo["wheelbase"]
    y_rh = geo.get("y_rh", 70)
    head_tube_angle = geo["head_tube_angle"]
    head_tube_len = geo["head_tube_len"]

    sta = math.radians(seat_tube_angle)
    hta = math.radians(head_tube_angle)

    # Bottom bracket horizontal position (chainstay is the hypotenuse)
    bb_x = math.sqrt(chainstay_len**2 - y_rh**2)

    # Key frame points
    rear_axle = (0, y_rh)
    bb = (bb_x, 0)
    st_top = (bb_x - seat_tube_len * math.cos(sta),
              seat_tube_len * math.sin(sta))
    ht_top = (bb_x + reach, stack)
    ht_bot = (ht_top[0] + head_tube_len * math.cos(hta),
              ht_top[1] - head_tube_len * math.sin(hta))
    front_axle = (wheelbase, y_rh)

    traces = []

    # --- Frame tubes ---
    tube_segments = [
        ("Chainstay",  rear_axle, bb,        2),
        ("Seat stay",  rear_axle, st_top,    2),
        ("Seat tube",  bb,        st_top,    2),
        ("Top tube",   st_top,    ht_top,    2),
        ("Head tube",  ht_top,    ht_bot,    3.5),
        ("Down tube",  bb,        ht_bot,    2),
        ("Fork",       ht_bot,    front_axle, 2),
    ]

    first = True
    for seg_name, p1, p2, width in tube_segments:
        traces.append(go.Scatter(
            x=[p1[0], p2[0]], y=[p1[1], p2[1]],
            mode="lines",
            line=dict(color=color, width=width),
            name=name,
            legendgroup=name,
            showlegend=first,
            hoverinfo="text",
            hovertext=f"{name}<br>{seg_name}",
        ))
        first = False

    # --- Joint dots ---
    joints = [rear_axle, bb, st_top, ht_top, ht_bot, front_axle]
    jx, jy = zip(*joints)
    traces.append(go.Scatter(
        x=jx, y=jy, mode="markers",
        marker=dict(color=color, size=5),
        legendgroup=name, showlegend=False,
        hoverinfo="skip",
    ))

    # --- Wheels ---
    wheel_r = 336  # 700c
    for label, centre in [("Rear", rear_axle), ("Front", front_axle)]:
        wx, wy = make_circle(centre[0], centre[1], wheel_r)
        traces.append(go.Scatter(
            x=wx, y=wy, mode="lines",
            line=dict(color=color, width=1, dash="dot"),
            legendgroup=name, showlegend=False,
            hoverinfo="text",
            hovertext=f"{name}<br>{label} wheel (700c)",
            opacity=0.35,
        ))

    return traces


def build_figure(bikes):
    """Build a complete Plotly figure from a list of bike dicts."""
    fig = go.Figure()
    for b in bikes:
        for tr in bike_traces(b["geo"], b["color"], b["name"]):
            fig.add_trace(tr)

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(15, 12, 41, 0.95)",
        plot_bgcolor="rgba(15, 12, 41, 0.6)",
        font=dict(family="Inter, sans-serif", color="#e0e0ff"),
        title=dict(
            text="Bike Frame Geometry Comparison",
            font=dict(size=20, color="#c4b5fd"),
            x=0.5,
        ),
        xaxis=dict(
            title="mm",
            scaleanchor="y",
            scaleratio=1,
            gridcolor="rgba(255,255,255,0.06)",
            zerolinecolor="rgba(255,255,255,0.12)",
        ),
        yaxis=dict(
            title="mm",
            gridcolor="rgba(255,255,255,0.06)",
            zerolinecolor="rgba(255,255,255,0.12)",
        ),
        legend=dict(
            bgcolor="rgba(0,0,0,0.3)",
            bordercolor="rgba(255,255,255,0.1)",
            borderwidth=1,
            font=dict(size=13),
        ),
        margin=dict(l=60, r=30, t=60, b=50),
        height=650,
    )
    return fig


# ---------------------------------------------------------------------------
# UI — Header
# ---------------------------------------------------------------------------
st.markdown("""
<div class="main-header">
    <h1>🚴  Bike Drawer</h1>
    <p>Interactive road bike frame geometry comparator — powered by Plotly</p>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# UI — Sidebar
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("## Add a Bike")

    # --- Database picker ---
    st.markdown("### 📂 From Database")
    bike_name = st.selectbox("Bike Model", get_bike_names(), key="sel_bike")
    sizes = get_sizes(bike_name)
    size = st.selectbox("Size", sizes, key="sel_size")

    if st.button("Load & Add", key="btn_load"):
        geo = get_geometry(bike_name, size)
        if geo is not None:
            geo["y_rh"] = 70
            label = f"{bike_name}  {size}"
            st.session_state.bikes.append({
                "name": label,
                "geo": dict(geo),
                "color": next_color(),
            })

    st.divider()

    # --- Manual entry ---
    st.markdown("### ✏️ Manual Entry")
    with st.expander("Enter custom geometry", expanded=False):
        m_reach = st.number_input("Reach (mm)", value=391.0, step=1.0, key="m_reach")
        m_stack = st.number_input("Stack (mm)", value=567.0, step=1.0, key="m_stack")
        m_chain = st.number_input("Chainstay (mm)", value=405.0, step=1.0, key="m_chain")
        m_wb = st.number_input("Wheelbase (mm)", value=988.0, step=1.0, key="m_wb")
        m_stl = st.number_input("Seat tube len (mm)", value=520.0, step=1.0, key="m_stl")
        m_sta = st.number_input("Seat tube angle (°)", value=73.5, step=0.25, key="m_sta")
        m_hta = st.number_input("Head tube angle (°)", value=73.25, step=0.25, key="m_hta")
        m_htl = st.number_input("Head tube len (mm)", value=155.0, step=1.0, key="m_htl")
        m_name = st.text_input("Bike name", value="Custom Bike", key="m_name")

        if st.button("Add Custom Bike", key="btn_custom"):
            st.session_state.bikes.append({
                "name": m_name,
                "geo": {
                    "reach": m_reach,
                    "stack": m_stack,
                    "chainstay_len": m_chain,
                    "wheelbase": m_wb,
                    "seat_tube_len": m_stl,
                    "seat_tube_angle": m_sta,
                    "head_tube_angle": m_hta,
                    "head_tube_len": m_htl,
                    "y_rh": 70,
                },
                "color": next_color(),
            })

    st.divider()

    # --- Manage bikes ---
    if st.session_state.bikes:
        st.markdown("### 🗑️ Manage")
        if st.button("Clear All", key="btn_clear"):
            st.session_state.bikes = []
            st.session_state.color_idx = 0
            st.rerun()

        remove_idx = None
        for i, b in enumerate(st.session_state.bikes):
            col1, col2 = st.columns([4, 1])
            with col1:
                st.markdown(
                    f'<span style="color:{b["color"]}">●</span> {b["name"]}',
                    unsafe_allow_html=True,
                )
            with col2:
                if st.button("✕", key=f"rm_{i}"):
                    remove_idx = i
        if remove_idx is not None:
            st.session_state.bikes.pop(remove_idx)
            st.rerun()

# ---------------------------------------------------------------------------
# UI — Main area
# ---------------------------------------------------------------------------
bikes = st.session_state.bikes

if not bikes:
    st.info(
        "👈 Use the sidebar to load bikes from the database or enter custom "
        "geometry. Multiple bikes can be overlaid for comparison."
    )
else:
    # Plotly chart
    fig = build_figure(bikes)
    st.plotly_chart(fig, use_container_width=True, key="main_chart")

    # Comparison table
    st.markdown("### 📊 Geometry Comparison")
    headers = [
        "Bike", "Reach", "Stack", "Chainstay", "Wheelbase",
        "Seat tube len", "Seat tube ang", "Head tube ang", "Head tube len",
    ]
    rows_html = ""
    for b in bikes:
        g = b["geo"]
        rows_html += f"""<tr>
            <td><span style="color:{b['color']}">●</span> {b['name']}</td>
            <td>{g['reach']}</td>
            <td>{g['stack']}</td>
            <td>{g['chainstay_len']}</td>
            <td>{g['wheelbase']}</td>
            <td>{g['seat_tube_len']}</td>
            <td>{g['seat_tube_angle']}°</td>
            <td>{g['head_tube_angle']}°</td>
            <td>{g['head_tube_len']}</td>
        </tr>"""

    st.markdown(f"""
    <div style="overflow-x:auto; border-radius:12px; border:1px solid rgba(255,255,255,0.1);
                background:rgba(255,255,255,0.03); margin-top:0.5rem;">
    <table style="width:100%; border-collapse:collapse; font-size:0.9rem;">
        <thead>
            <tr style="border-bottom:2px solid rgba(139,92,246,0.3);">
                {''.join(f'<th style="padding:0.7rem 1rem; text-align:left; color:#a78bfa; font-weight:600;">{h}</th>' for h in headers)}
            </tr>
        </thead>
        <tbody>
            {rows_html}
        </tbody>
    </table>
    </div>
    <style>
        table tbody tr {{
            border-bottom: 1px solid rgba(255,255,255,0.05);
        }}
        table tbody tr:hover {{
            background: rgba(139,92,246,0.08);
        }}
        table td {{
            padding: 0.6rem 1rem;
            color: #e0e0ff;
        }}
    </style>
    """, unsafe_allow_html=True)
