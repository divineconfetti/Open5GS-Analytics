import streamlit as st
import plotly.graph_objects as go
from database import get_latest_analytics, get_recent_analytics
from streamlit_autorefresh import st_autorefresh
from datetime import datetime

TIMESTAMP = 1
CURRENT_GNBS = 2
CURRENT_UES = 3
HTTP_404_ERRORS = 15

st.set_page_config(
    page_title="Open5GS Analytics Dashboard",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded"
)

st_autorefresh(interval=5000, key="dashboard_refresh")

st.markdown("""
<style>

:root{
    --bg:#0E1117;
    --card:#161B22;
    --border:#30363D;
    --text:#F0F6FC;
    --muted:#8B949E;
    --blue:#3B82F6;
    --green:#22C55E;
    --red:#EF4444;
}

.stApp{
    background:var(--bg);
}

.block-container{
    padding:1.5rem 2.5rem;
}

section[data-testid="stSidebar"]{
    background:#11161D;
    border-right:1px solid var(--border);
}

.dashboard-title{
    text-align:center;
    color:var(--text);
    font-size:38px;
    font-weight:700;
    margin-bottom:4px;
}

.dashboard-subtitle{
    text-align:center;
    color:var(--muted);
    font-size:15px;
    margin-bottom:28px;
}

.section-title{
    color:var(--text);
    font-size:22px;
    font-weight:600;
    margin-top:24px;
    margin-bottom:14px;
}

.metric-card{
    background:var(--card);
    border:1px solid var(--border);
    border-left:5px solid var(--blue);
    border-radius:14px;
    padding:20px;
    min-height:125px;
    transition:all .25s ease;
}

.metric-card:hover{
    transform:translateY(-4px);
    border-color:var(--blue);
    box-shadow:0 0 18px rgba(59,130,246,.18);
}

.metric-title{
    color:var(--muted);
    font-size:14px;
    font-weight:500;
}

.metric-value{
    color:var(--text);
    font-size:42px;
    font-weight:700;
    margin-top:12px;
}

.chart-card{
    background:var(--card);
    border:1px solid var(--border);
    border-radius:14px;
    padding:12px;
    transition:.25s;
}

.chart-card:hover{
    border-color:var(--blue);
}

.footer{
    margin-top:28px;
    color:var(--muted);
    font-size:13px;
}

hr{
    border:none;
    border-top:1px solid var(--border);
    margin:18px 0;
}

</style>
""", unsafe_allow_html=True)
with st.sidebar:

    st.markdown("## Dashboard Controls")

    history_limit = st.selectbox(
        "History",
        options=[20, 50, 100],
        index=1
    )

    st.divider()

    st.markdown("#### Refresh Interval")
    st.caption("Every 5 Seconds")

    st.divider()

latest = get_latest_analytics()

if latest is None:
    st.warning("No analytics data available.")
    st.stop()

rows = get_recent_analytics(history_limit)[::-1]

timestamps = [row[TIMESTAMP] for row in rows]
gnbs = [row[CURRENT_GNBS] for row in rows]
ues = [row[CURRENT_UES] for row in rows]
http_errors = [row[HTTP_404_ERRORS] for row in rows]

http = latest[HTTP_404_ERRORS]
gnb = latest[CURRENT_GNBS]
ue = latest[CURRENT_UES]

if http == 0 and gnb > 0:
    status = "Healthy"
    status_color = "#22C55E"
elif http <= 10:
    status = "Warning"
    status_color = "#F59E0B"
else:
    status = "Critical"
    status_color = "#EF4444"

st.sidebar.markdown("#### Network Status")

st.sidebar.markdown(
    f"""
    <div style="
        background:{status_color};
        color:white;
        padding:10px;
        border-radius:8px;
        text-align:center;
        font-weight:600;">
        {status}
    </div>
    """,
    unsafe_allow_html=True
)

def metric_card(title, value, color):
    st.markdown(
        f"""
        <div class="metric-card" style="border-left:5px solid {color};">
            <div class="metric-title">{title}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

def chart_card(fig):
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": False,
            "displaylogo": False,
            "responsive": True,
            "scrollZoom": False
        }
    )

    st.markdown("</div>", unsafe_allow_html=True)

def create_chart(title, x, y, color):
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=x,
            y=y,
            mode="lines+markers",
            line=dict(
                color=color,
                width=3,
                shape="spline"
            ),
            marker=dict(
                size=8,
                line=dict(
                    color="white",
                    width
                    =1
                )
            ),
            hovertemplate="<b>%{x}</b><br>Value: %{y}<extra></extra>"
        )
    )

    fig.update_layout(
        title=title,
        height=380,
        template="plotly_dark",
        paper_bgcolor="#161B22",
        plot_bgcolor="#161B22",
        margin=dict(
            l=20,
            r=20,
            t=45,
            b=20
        ),
        hovermode="x unified",
        font=dict(
            color="white",
            size=13
        ),
        xaxis=dict(
            showgrid=False,
            tickangle=-30,
            zeroline=False
        ),
        yaxis=dict(
            gridcolor="#30363D",
            zeroline=False
        )
    )

    return fig
st.markdown("""
<div class="dashboard-title">
    Open5GS Analytics Dashboard
</div>

<div class="dashboard-subtitle">
    Real-Time 5G Core Network Monitoring
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-title">Network Overview</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    metric_card("Current gNBs", latest[CURRENT_GNBS], "#22C55E")

with col2:
    metric_card("Active AMF UEs", latest[CURRENT_UES], "#3B82F6")

with col3:
    metric_card("HTTP 404 Errors", latest[HTTP_404_ERRORS], "#EF4444")

st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

st.markdown('<div class="section-title">HTTP 404 Error Trend</div>', unsafe_allow_html=True)

chart_card(
    create_chart(
        "",
        timestamps,
        http_errors,
        "#EF4444"
    )
)

st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)

left, right = st.columns(2)

with left:
    st.markdown('<div class="section-title">Active AMF UEs</div>', unsafe_allow_html=True)

    chart_card(
        create_chart(
            "",
            timestamps,
            ues,
            "#3B82F6"
        )
    )

with right:
    st.markdown('<div class="section-title">Active gNBs</div>', unsafe_allow_html=True)

    chart_card(
        create_chart(
            "",
            timestamps,
            gnbs,
            "#22C55E"
        )
    )

try:
    last_updated = datetime.strptime(
        str(timestamps[-1]),
        "%Y-%m-%d %H:%M:%S"
    ).strftime("%d %b %Y %H:%M:%S")
except:
    last_updated = str(timestamps[-1])

st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

st.markdown(f"""
<div class="footer">
<hr>

<div style="display:flex;justify-content:space-between;align-items:center;">

<div>
<strong>Open5GS Analytics Dashboard</strong><br>
<span style="color:#8B949E;">Open5GS v2.8.0</span>
</div>

<div style="text-align:right;">
<div>Refresh: 5 Seconds</div>
<div>Status:
<span style="color:{status_color};font-weight:600;">
{status}
</span>
</div>
<div>Last Updated: {last_updated}</div>
</div>

</div>
</div>
""", unsafe_allow_html=True)