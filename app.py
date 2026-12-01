"""Xu Jie — personal site (Streamlit, dark theme).

Run locally:  streamlit run app.py
"""

import base64
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Xu Jie · Business analytics", page_icon="assets/portrait.jpg", layout="wide",
                   initial_sidebar_state="collapsed")

ASSETS = Path(__file__).parent / "assets"
DEMO_URL = "https://dance-heritage.onrender.com"
REPO_URL = "https://github.com/chagou313/DanceDjangoProject"
MANGO_URL = "https://mangowit.onrender.com"
EMAIL = "XUJI0030@e.ntu.edu.sg"

# ---------------------------------------------------------------- tokens
BG, SURFACE, TEXT, SOFT, DIM = "#07080D", "#11131C", "#E8EAF2", "#B9BDD0", "#8A90A8"
VIOLET, TEAL, PINK, AMBER, SKY = "#8B7BFF", "#2DD4BF", "#F472B6", "#FBBF24", "#60A5FA"
HAIR = "rgba(255,255,255,0.09)"


def b64(name: str) -> str:
    return base64.b64encode((ASSETS / name).read_bytes()).decode()


def html(markup: str) -> None:
    """Render raw HTML; collapse indentation so Markdown never treats it as a code block."""
    st.markdown(" ".join(line.strip() for line in markup.splitlines() if line.strip()), unsafe_allow_html=True)


FONT_FACES = "".join(
    f"@font-face {{font-family: '{fam}'; font-weight: {w}; font-display: swap; "
    f"src: url(data:font/woff2;base64,{b64('fonts/' + fn)}) format('woff2');}}"
    for fam, w, fn in [
        ("Bricolage Grotesque", 500, "bricolage-grotesque-latin-500-normal.woff2"),
        ("Bricolage Grotesque", 700, "bricolage-grotesque-latin-700-normal.woff2"),
        ("Bricolage Grotesque", 800, "bricolage-grotesque-latin-800-normal.woff2"),
        ("IBM Plex Sans", 400, "ibm-plex-sans-latin-400-normal.woff2"),
        ("IBM Plex Sans", 500, "ibm-plex-sans-latin-500-normal.woff2"),
        ("IBM Plex Sans", 600, "ibm-plex-sans-latin-600-normal.woff2"),
    ]
)

st.markdown(
    f"""
<style>
{FONT_FACES}
html, body, .stMarkdown, p, li, label, input, button {{font-family: 'IBM Plex Sans', sans-serif;}}
h1, h2, h3, h4 {{font-family: 'Bricolage Grotesque', sans-serif !important; color: #fff !important; letter-spacing: -0.02em;}}
header[data-testid="stHeader"], [data-testid="stSidebar"], [data-testid="collapsedControl"] {{display: none;}}
.stApp {{background:
    radial-gradient(700px 520px at 8% -6%, rgba(91,61,245,.38), transparent 70%),
    radial-gradient(640px 560px at 100% 18%, rgba(14,165,164,.26), transparent 70%),
    radial-gradient(900px 600px at 50% 120%, rgba(91,61,245,.14), transparent 70%), {BG};
    background-attachment: fixed;}}
.block-container {{max-width: 1120px; padding-top: 1.6rem; padding-bottom: 5rem;}}
.stMarkdown a, a {{color: {VIOLET} !important;}}
p, li {{color: {SOFT};}}
strong {{color: #fff;}}

/* nav */
.nav {{display: flex; justify-content: space-between; align-items: center; padding: 6px 0 36px 0;}}
.nav .logo {{font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 1.2rem; color: #fff;}}
.nav .links a {{color: {SOFT} !important; text-decoration: none; margin-left: 28px; font-size: .95rem;}}
.nav .links a:hover {{color: #fff !important;}}

/* hero */
.hero {{display: grid; grid-template-columns: 1.35fr 1fr; gap: 48px; align-items: center;}}
.badge {{display: inline-flex; align-items: center; gap: 9px; padding: 6px 14px; border: 1px solid rgba(255,255,255,.14);
         border-radius: 999px; background: rgba(255,255,255,.05); font-size: .88rem; color: #C9CDE0;}}
.badge i {{width: 8px; height: 8px; border-radius: 50%; background: #22D3A6; box-shadow: 0 0 10px #22D3A6;
           animation: pulse 2.4s ease-in-out infinite;}}
@keyframes pulse {{50% {{opacity: .35;}}}}
@media (prefers-reduced-motion: reduce) {{.badge i {{animation: none;}}}}
.hero .title {{font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: clamp(3rem, 6.6vw, 5.6rem);
              line-height: .98; letter-spacing: -0.035em; margin: 22px 0 20px 0;
              background: linear-gradient(92deg, #fff 0%, #C9C2FF 48%, #6EE7D8 100%);
              -webkit-background-clip: text; background-clip: text; color: transparent;}}
.hero .lede {{font-size: 1.2rem; line-height: 1.6; color: {SOFT}; max-width: 32em; margin: 0 0 28px 0; text-wrap: pretty;}}
.hero .lede b {{color: #fff; font-weight: 600;}}
.hero .name {{font-size: 1rem; color: {DIM}; margin: 0 0 26px 0;}}
.hero .name b {{color: #fff;}}
.btns {{display: flex; flex-wrap: wrap; gap: 12px;}}
.btn {{padding: 12px 20px; border-radius: 12px; font-weight: 600; text-decoration: none !important; font-size: .98rem;}}
.btn.p {{background: #fff; color: {BG} !important;}}
.btn.s {{border: 1px solid rgba(255,255,255,.18); background: rgba(255,255,255,.04); color: #fff !important;}}
.btn .live {{display: inline-block; width: 7px; height: 7px; border-radius: 50%; background: #22D3A6;
             margin-right: 9px; vertical-align: middle; position: relative; top: -1px;}}
.btn-note {{font-size: .85rem; color: {DIM}; margin: 16px 0 0 0 !important;}}
.btn:focus-visible {{outline: 2px solid {VIOLET}; outline-offset: 3px;}}
.photo {{justify-self: end; width: min(380px, 100%); aspect-ratio: 6 / 7; border-radius: 28px; overflow: hidden;
         border: 1px solid rgba(255,255,255,.16); box-shadow: 0 30px 90px rgba(91,61,245,.35), 0 0 0 6px rgba(255,255,255,.03);}}
.photo img {{width: 100%; height: 100%; object-fit: cover; object-position: top; display: block;}}
@media (max-width: 800px) {{ .hero {{grid-template-columns: 1fr;}} .photo {{justify-self: start; width: 260px;}}
                             .nav .links {{display: none;}} }}

/* glass */
.stats {{display: grid; grid-template-columns: repeat(var(--cols, 4), 1fr); gap: 14px; margin: 40px 0 34px 0;}}
.glass {{background: rgba(255,255,255,.04); border: 1px solid {HAIR}; border-radius: 18px; padding: 20px 22px;
         backdrop-filter: blur(10px);}}
.stats b {{font-family: 'Bricolage Grotesque', sans-serif; font-size: 2.2rem; font-weight: 700; color: #fff; display: block;
           line-height: 1.1;}}
.stats span {{font-size: .9rem; color: {DIM}; display: block; margin-top: 6px; line-height: 1.4;}}
@media (max-width: 800px) {{ .stats {{grid-template-columns: 1fr 1fr;}} }}

/* tabs and segmented controls */
.stTabs [data-baseweb="tab-list"] {{gap: 6px; border-bottom: 1px solid {HAIR}; background: transparent;}}
.stTabs [role="tab"] {{padding: 8px 14px; border-radius: 10px 10px 0 0;}}
.stTabs [role="tab"] p {{font-family: 'Bricolage Grotesque', sans-serif !important; font-size: 1.08rem !important;
                        font-weight: 700 !important; color: {DIM};}}
.stTabs [role="tab"][aria-selected="true"] p {{color: #fff;}}
.stTabs [data-baseweb="tab-highlight"] {{background: linear-gradient(90deg, {VIOLET}, {TEAL});}}
.stTabs [data-baseweb="tab-panel"] {{padding-top: 28px;}}
[data-testid="stButtonGroup"] button {{border-radius: 10px !important;}}

/* content blocks */
.lead {{font-size: 1.12rem; line-height: 1.65; color: {SOFT}; max-width: 64ch;}}
.dim {{color: {DIM}; font-size: .93rem; line-height: 1.55;}}
.grid2 {{display: grid; grid-template-columns: 1fr 1fr; gap: 14px;}}
.grid3 {{display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px;}}
@media (max-width: 800px) {{ .grid2, .grid3 {{grid-template-columns: 1fr;}} }}
.glass h4 {{margin: 0 0 6px 0; font-size: 1.08rem;}}
.glass p {{margin: 0; color: {DIM}; font-size: .94rem; line-height: 1.55;}}
.kicker {{font-size: .82rem; color: {VIOLET}; margin-bottom: 8px; font-weight: 600;}}
.tag {{display: inline-block; padding: 4px 11px; margin: 0 6px 8px 0; border-radius: 999px; font-size: .84rem;
       border: 1px solid rgba(255,255,255,.14); color: #DADDEB; background: rgba(255,255,255,.03);}}
.tag.v {{border-color: rgba(139,123,255,.45); color: #C9C2FF;}} .tag.t {{border-color: rgba(45,212,191,.45); color: #99F0E2;}}
.tag.p {{border-color: rgba(244,114,182,.45); color: #F9B4D6;}} .tag.a {{border-color: rgba(251,191,36,.45); color: #FCD98A;}}
.steps {{display: grid; grid-template-columns: repeat(6, 1fr); gap: 10px; margin: 8px 0;}}
.steps div {{background: rgba(255,255,255,.04); border: 1px solid {HAIR}; border-radius: 14px; padding: 14px;}}
.steps b {{display: block; font-family: 'Bricolage Grotesque', sans-serif; font-size: 1.6rem; color: transparent;
           background: linear-gradient(90deg, {VIOLET}, {TEAL}); -webkit-background-clip: text; background-clip: text;}}
.steps span {{color: #fff; font-size: .95rem;}}
@media (max-width: 800px) {{ .steps {{grid-template-columns: 1fr 1fr;}} }}
.chapter {{display: grid; grid-template-columns: 84px 1fr; gap: 16px; padding: 16px 0; border-top: 1px solid {HAIR};}}
.chapter .yr {{font-family: 'Bricolage Grotesque', sans-serif; font-size: 1.6rem; font-weight: 800; color: transparent;
               background: linear-gradient(90deg, #C9C2FF, {TEAL}); -webkit-background-clip: text; background-clip: text;}}
.chapter h4 {{margin: 2px 0 4px 0;}}
.chapter p {{margin: 0; color: {DIM}; line-height: 1.6; max-width: 70ch;}}
.shot {{border-radius: 16px; overflow: hidden; border: 1px solid rgba(255,255,255,.12); box-shadow: 0 20px 60px rgba(0,0,0,.45);}}
.shot img {{display: block; width: 100%;}}
.cap {{font-size: .86rem; color: {DIM}; margin: 8px 0 20px 2px;}}
div[data-testid="stGraphVizChart"] {{background: rgba(255,255,255,.03); border: 1px solid {HAIR}; border-radius: 18px; padding: 10px;}}
.spec {{display: grid; grid-template-columns: 170px 1fr; margin: 10px 0 22px 0; border-top: 1px solid {HAIR};}}
.spec dt, .spec dd {{margin: 0; padding: 12px 0; border-bottom: 1px solid {HAIR}; line-height: 1.6;}}
.spec dt {{color: #fff; font-weight: 600; font-size: .95rem; padding-right: 16px;}}
.spec dd {{color: {SOFT}; font-size: .96rem;}}
.spec code, .tb code {{font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: .86em; color: #C9C2FF;
                      background: rgba(139,123,255,.12); padding: 1px 6px; border-radius: 6px;}}
@media (max-width: 800px) {{ .spec {{grid-template-columns: 1fr;}} .spec dt {{border-bottom: none; padding-bottom: 0;}} }}
.tb {{margin: 6px 0 20px 0; padding-left: 20px;}}
.tb li {{color: {SOFT}; line-height: 1.6; margin-bottom: 8px; max-width: 78ch;}}
.tb li::marker {{color: {VIOLET};}}
h4.sec {{margin: 26px 0 6px 0 !important; font-size: 1.15rem;}}
.gallery {{display: grid; grid-template-columns: repeat(var(--gcols, 3), 1fr); gap: 14px; margin: 18px 0 8px 0;}}
.gallery figure {{margin: 0;}}
.gallery img {{width: 100%; aspect-ratio: var(--ratio, 4 / 3); object-fit: cover; display: block; border-radius: 16px;
               border: 1px solid rgba(255,255,255,.12);}}
.gallery figcaption {{font-size: .86rem; color: {DIM}; margin: 8px 0 6px 2px; line-height: 1.4;}}
@media (max-width: 800px) {{ .gallery {{grid-template-columns: 1fr 1fr;}} }}
.cta {{text-align: center; padding: 44px 24px; margin-top: 30px;}}
.cta h2 {{font-size: 2.4rem; margin: 0 0 10px 0;}}
.cta p {{max-width: 52ch; margin: 0 auto 22px auto; line-height: 1.6;}}
.cta .btns {{justify-content: center;}}
</style>
""",
    unsafe_allow_html=True,
)


def stats(items):
    cells = "".join(f'<div class="glass"><b>{v}</b><span>{k}</span></div>' for v, k in items)
    html(f'<div class="stats" style="--cols: {len(items)}">{cells}</div>')


def glass_grid(items, cols=2, kicker=None):
    cls = "grid2" if cols == 2 else "grid3"
    cells = "".join(
        f'<div class="glass">{f"<div class=kicker>{k}</div>" if k else ""}<h4>{t}</h4><p>{d}</p></div>'
        for k, t, d in items
    )
    html(f'<div class="{cls}">{cells}</div>')


def tags(items, tone=""):
    return "".join(f'<span class="tag {tone}">{i}</span>' for i in items)


def shot(name, caption):
    html(f'<div class="shot"><img src="data:image/jpeg;base64,{b64(name)}" alt="{caption}"></div>'
         f'<div class="cap">{caption}</div>')


def spec(rows):
    """Label / detail rows for technical write-ups."""
    html('<dl class="spec">' + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in rows) + "</dl>")


def bullets(items):
    html('<ul class="tb">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>")


def gallery(items, cols=3, ratio="4 / 3"):
    """A row of photos cropped to one shape, each with a caption."""
    cells = "".join(
        f'<figure><img src="data:image/jpeg;base64,{b64(f)}" alt="{c}" style="object-position: {pos}">'
        f"<figcaption>{c}</figcaption></figure>"
        for f, c, pos in [(i + ("center",))[:3] for i in items]
    )
    html(f'<div class="gallery" style="--gcols: {cols}; --ratio: {ratio}">{cells}</div>')


def style_fig(fig, height=360):
    fig.update_layout(
        height=height, margin=dict(l=8, r=8, t=40, b=8), plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family="IBM Plex Sans, sans-serif", color=SOFT, size=13),
        legend=dict(orientation="h", y=1.12, x=0, title=None, font=dict(color=SOFT)),
        title_font=dict(family="Bricolage Grotesque, sans-serif", size=17, color="#fff"),
        hoverlabel=dict(bgcolor=SURFACE, bordercolor=VIOLET, font=dict(color=TEXT)),
    )
    fig.update_xaxes(gridcolor="rgba(255,255,255,.07)", zeroline=False, linecolor="rgba(255,255,255,.12)")
    fig.update_yaxes(gridcolor="rgba(255,255,255,.07)", zeroline=False, linecolor="rgba(255,255,255,.12)")
    return fig


def flow(body: str, accent: str = VIOLET) -> None:
    st.graphviz_chart(
        f'digraph {{ rankdir=LR; bgcolor="transparent"; '
        f'node [shape=box style="rounded,filled" fillcolor="#151826" color="{accent}" fontcolor="{TEXT}" '
        f'fontname="IBM Plex Sans" fontsize=12 margin="0.18,0.1"]; '
        f'edge [color="#6B7190" arrowsize=0.7]; {body} }}'
    )


PLOT_CFG = {"displayModeBar": False}

# ================================================================ NAV + HERO
html(
    f"""
<div class="nav"><span class="logo">Xu Jie</span>
  <span class="links"><a href="mailto:{EMAIL}">Email</a>
  <a href="https://www.linkedin.com/in/ntu-xujie/" target="_blank">LinkedIn</a>
  <a href="https://github.com/chagou313" target="_blank">GitHub</a></span></div>
<section class="hero">
  <div>
    <span class="badge"><i></i>Open to internships in Singapore, Jan to Aug 2027</span>
    <div class="title">Turning business data into decisions.</div>
    <p class="lede">I’m <b>Xu Jie</b> (徐婕), an MSc Business Analytics student at NTU. I build dashboards and AI tools
    that sales teams use every day.</p>
    <div class="btns"><a class="btn p" href="mailto:{EMAIL}">Email me</a>
    <a class="btn s" href="{DEMO_URL}" target="_blank"><i class="live"></i>Dance heritage platform</a>
    <a class="btn s" href="{MANGO_URL}" target="_blank"><i class="live"></i>Mangowit</a></div>
    <p class="btn-note">Both projects are live. The free servers take about a minute to wake up.</p>
  </div>
  <div class="photo"><img src="data:image/jpeg;base64,{b64('portrait.jpg')}" alt="Portrait of Xu Jie"></div>
</section>
"""
)

html('<div style="height: 56px"></div>')

tab_exp, tab_proj, tab_growth, tab_journey, tab_about = st.tabs(
    ["Experience", "Projects", "Growth map", "Journey", "About"])

# ================================================================ EXPERIENCE
with tab_exp:
    role = st.segmented_control("Role", ["NIO", "Ricoh", "Hero Esports"], default="NIO",
                                label_visibility="collapsed") or "NIO"

    if role == "NIO":
        st.markdown("### NIO, Digitalization Team")
        html('<p class="dim">Data Analyst Intern, October 2025 to June 2026 (9 months). Sales digitalization for NIO '
             'and its ONVO brand.</p>')
        html(tags(["SQL", "Trino", "Spark SQL", "Data warehouse", "Internal BI platform", "LLM prompt & rule design",
                   "Wukong data platform"], "v"))
        html('<p class="lead">I worked between the data warehouse and the sales organisation: writing SQL to turn raw '
             'lead, order and staff tables into metrics, building the dashboards that HQ, regional heads, store '
             'managers and reps used every day, and designing an LLM system that scores how reps explain the car on '
             'test drives.</p>')
        stats([("20+", "dashboards built and iterated"), ("180 days", "of lead history in one funnel"),
               ("2,400+", "reps scored by the LLM system"), ("6", "vehicle versions mapped")])
        sub = st.tabs(["Data & dashboards", "Lead funnel", "LLM quality engine", "Test-drive analysis"])
        with sub[0]:
            st.markdown("#### From warehouse tables to dashboards")
            spec([
                ("Data sources", "Warehouse tables for leads, channels, test drives, intent deposits, locked and "
                 "delivered orders, store traffic and staff records."),
                ("Querying", "SQL on <code>Trino</code> and <code>Spark SQL</code> to join lead, order and staff "
                 "tables and aggregate them for each dashboard."),
                ("Cleaning", "Unified lead and channel fields across sources and reclassified ONVO campaign channels "
                 "into one taxonomy, so conversion could be compared by channel."),
                ("Drill-down", "Every view drills down the sales organisation: region, district, squad, store and "
                 "individual rep."),
                ("Delivery", "Built on the internal BI platform and iterated with each user group."),
            ])
            st.markdown("#### What the dashboards answer")
            glass_grid([
                ("People", "HR", "Attrition; operating profit by team and by rep; and the new-hire funnel from first "
                 "contact to trust-building, lock and delivery."),
                ("Sales", "Orders", "Sales by model and by order stage: deposit, lock and delivery."),
                ("Launch", "New-car launch", "Daily sales by model, region company and store; purchase intent and "
                 "deposits; locks, deposits and test drives against HQ’s launch targets, from squad, district and "
                 "region views."),
                ("Daily work", "Sales workbench", "For store managers, each rep’s daily contacts, trust-building and "
                 "locks. For reps, their own customer pool and who needs a call today."),
                ("Leads", "High-intent pool", "Filters customers that reps tagged as high-intent but nobody followed "
                 "up effectively, and turns them into a new call list for reassignment."),
                ("Value", "Customer value (eATV)", "The expected revenue from each customer, and how contacts and "
                 "follow-ups by a rep change that value."),
            ], cols=3)
        with sub[1]:
            st.markdown("#### A 180-day lead-to-order funnel")
            html('<p class="lead">Lead, test-drive and order data sat in separate tables. I joined them into one '
                 'record per lead covering 180 days, so managers could see where conversion breaks down.</p>')
            flow('a [label="Browse"]; b [label="Follow-up"]; c [label="Connect"]; d [label="Test drive"]; '
                 f'e [label="Lock order" fillcolor="#221C4A" penwidth=2]; '
                 'src [label="Lead, channel, test-drive\\nand order tables\\n(Trino / Spark SQL)" shape=note '
                 'color="#6B7190"]; a -> b -> c -> d -> e; src -> a [style=dashed arrowhead=none];')
            spec([
                ("Join logic", "Brought browsing, follow-up, connection, test-drive and lock-order data together for "
                 "each lead across a 180-day window."),
                ("Metrics", "Stage-to-stage and end-to-end conversion rates, usable at every level of the org "
                 "hierarchy."),
                ("Use", "Sales performance reviews: comparing regions, squads and reps on the same definitions."),
            ])
        with sub[2]:
            st.markdown("#### Scoring test-drive explanations with an LLM")
            html('<p class="lead">How well reps explained assisted-driving features used to be judged by ear. I '
                 'turned recordings into a consistent, explainable score that every rep in the country is measured '
                 'on.</p>')
            flow('r [label="Test-drive\\nrecordings"]; t [label="Transcripts"]; '
                 'f [label="Framework\\n9 scenarios, 2 safety rules\\n100-point scale"]; '
                 'l [label="LLM scoring\\nkeywords, completeness,\\nterminology, safety, tone"]; '
                 'o [label="4 explainable\\nresult types"]; '
                 'p [label="Wukong data platform\\n2,400+ reps, regional gaps" fillcolor="#0F3B38" penwidth=2]; '
                 'r -> t -> l; f -> l; l -> o -> p;', TEAL)
            spec([
                ("Framework", "Broke unstructured transcripts into 9 feature scenarios and 2 safety rules, scored on a "
                 "100-point scale, so every region uses one definition of a good explanation."),
                ("Scoring logic", "Designed the LLM’s semantic checks: keyword hits, how completely each scenario is "
                 "demonstrated, correction of technical terms, safety boundaries, and detection of negative "
                 "phrasing."),
                ("Explainability", "Every score comes with one of 4 result types, so a rep or manager can see why it "
                 "was given."),
                ("Rule mapping", "Mapped data scope and rules for 6 versions of the ONVO L80 and L90."),
                ("Integration", "Pushed the scores into the company’s Wukong data platform for capability "
                 "assessment and regional comparison across 2,400+ reps."),
            ])
        with sub[3]:
            st.markdown("#### What do the best test drives have in common?")
            html('<p class="lead">I used the scores to study the best reps, then fed what I found back into the '
                 'scoring rules.</p>')
            spec([
                ("Sample", "May data: the top 100 test drives by explanation score plus the top 100 by reps with the "
                 "best sales, about 200 recordings in total."),
                ("Framework", "11 dimensions (9 scenarios and 2 safety rules), combining scores, keyword recognition, "
                 "demonstration flow and customer interaction."),
                ("Analysis", "Cross-compared high and low scorers at rep, squad and district level to find what top "
                 "performers share and why low scores happen."),
                ("Outcome", "A 6-step demo guide for 2,400+ reps across 6 vehicle versions, and at least one round "
                 "of changes to the scoring rules."),
            ])
            steps = ["Preview", "Demonstrate", "Explain the feature", "Turn it into a benefit", "Safety note",
                     "Confirm feedback"]
            html('<div class="steps">' + "".join(f"<div><b>{i + 1}</b><span>{s}</span></div>"
                                                 for i, s in enumerate(steps)) + "</div>")

    elif role == "Ricoh":
        st.markdown("### Ricoh (China)")
        html('<p class="dim">Data Analyst Intern, July to August 2025. Sales operations for office equipment and '
             'maintenance contracts.</p>')
        html(tags(["Excel: XLOOKUP, SUMIFS", "Power BI", "KPI reporting"], "a"))
        stats([("15", "sales reps tracked monthly"), ("35", "client contracts monitored"),
               ("2", "dashboard views: industry and region")])
        flow('s [label="Sales and contract\\nrecords"]; x [label="Excel model\\nvolume and revenue per rep"]; '
             'k [label="KPI review and\\nunder-performance diagnosis"]; b [label="Power BI\\nby industry and region"]; '
             'd [label="New-market\\nexpansion decisions"]; c [label="35 maintenance\\ncontracts"]; '
             't [label="Monthly trend\\nreport"]; s -> x -> k; x -> b -> d; s -> c -> t;', AMBER)
        spec([
            ("KPI model", "Excel model using <code>XLOOKUP</code> to match sales records to reps and "
             "<code>SUMIFS</code> to total machine volume and revenue per rep each month."),
            ("Dashboards", "Power BI reports by industry and region to monitor monthly customer coverage and point "
             "to markets worth expanding into."),
            ("Contracts", "Tracked maintenance contracts for 35 corporate clients and consolidated monthly trend "
             "reports for the sales team."),
        ])
        gallery([("ricoh-team.jpg", "With my team at Ricoh’s Shanghai office, August 2025", "center 30%"),
                 ("ricoh-badge.jpg", "Intern badge, summer 2025", "center 55%")], cols=2)

    else:
        st.markdown("### Hero Esports (formerly VSPO)")
        html('<p class="dim">Commercial Client Execution Intern, April to September 2024, KPL Spring and Summer '
             'splits</p>')
        stats([("20+", "sponsor clients"), ("5+", "sponsorship reports"), ("18", "fan communities grown"),
               ("+25%", "community engagement")])
        spec([
            ("Client delivery", "Collected requirements from 20+ sponsors and tracked every contracted entitlement "
             "through two seasons."),
            ("Analysis", "Analysed sponsorship data and wrote 5+ reports on growth opportunities for the commercial "
             "team."),
            ("Content", "Grew 18 fan communities on Douyin and Xiaohongshu, lifting engagement 25% and adding "
             "3,000+ followers."),
        ])
        gallery([("hero-stage.jpg", "On the stage of a sponsor’s championship night, 2024", "center 55%"),
                 ("hero-wall.jpg", "The commercial team’s photo wall from KPL finals"),
                 ("hero-office.jpg", "The company office in Shanghai")], cols=3)

# ================================================================ PROJECTS
with tab_proj:
    proj = st.segmented_control("Project", ["Dance heritage platform", "Mangowit", "Nestlé CEO Challenge"],
                                default="Dance heritage platform", label_visibility="collapsed") \
        or "Dance heritage platform"

    if proj == "Dance heritage platform":
        st.markdown("### A platform for learning China’s heritage dances")
        html(f'<p class="dim">Graduation project, 2026. Built and deployed on my own. '
             f'<a href="{DEMO_URL}" target="_blank">Open the live site</a> (the free server takes about a minute to '
             f'wake up) or <a href="{REPO_URL}" target="_blank">read the code</a>.</p>')
        html(tags(["Python 3.13", "Django 5.1", "PostgreSQL", "SQLite", "pandas", "ECharts", "Qwen API",
                   "Render", "Cloudinary"], "t"))
        html('<p class="lead">I hold Level 11 in the China Dancers Association Chinese dance exam. Information about '
             'heritage dances is scattered across government lists and articles, so I built one place to learn '
             'them: a catalogue, a knowledge graph, a recommender, quizzes, a community and an AI assistant.</p>')
        stats([("356", "heritage dances and 379 inheritors"), ("1,149", "moves in the knowledge graph"),
               ("712", "quiz questions across 7 levels"), ("15,000 → 60", "queries per data migration")])
        a, b = st.columns(2, gap="medium")
        with a:
            shot("dance-home.jpg", "Home page")
            shot("dance-recommendations.jpg", "Recommendations that explain why each dance is suggested")
        with b:
            shot("dance-origin-projects.jpg", "Catalogue of all 356 dances")
            shot("dance-quiz-game.jpg", "Timed quiz levels with a wrong-answer book")

        html('<h4 class="sec">Architecture</h4>')
        flow('u [label="Browser"]; r [label="Render\\nGunicorn + Django" fillcolor="#0F3B38" penwidth=2]; '
             'w [label="WhiteNoise\\nstatic files"]; n [label="PostgreSQL\\non Neon" shape=cylinder]; '
             'c [label="Cloudinary\\nimages and video"]; q [label="Qwen via\\nDashScope"]; '
             'u -> r; r -> w; r -> n [label=" ORM" fontcolor="#8A90A8" fontsize=10]; r -> c; r -> q; '
             'u -> c [style=dashed];', TEAL)
        html('<p class="dim">7 Django apps, 32 models and 22 automated tests. SQLite locally, PostgreSQL in '
             'production.</p>')

        html('<h4 class="sec">Data model and knowledge graph</h4>')
        spec([
            ("Ingestion", "Management commands import the official lists of dances and inheritors from Excel with "
             "<code>pandas</code> and <code>openpyxl</code>."),
            ("Graph", "Each dance is a four-level hierarchy: dance, action module, move, knowledge point. 565 "
             "modules, 1,149 moves, 1,276 knowledge points and 1,209 learning resources, shown as cards or an "
             "ECharts force-directed graph."),
            ("Learning paths", "For any dance, generates a staged path from basic to advanced moves, and tracks "
             "practice time and proficiency per move."),
        ])

        html('<h4 class="sec">An explainable recommender</h4>')
        html('<p class="lead">Content-based scoring of every dance a learner hasn’t mastered. Each signal adds a '
             'plain-language reason, such as “difficulty 3, matches your level 2”.</p>')
        w = pd.DataFrame({"Signal": ["Difficulty match", "Category preference", "Overlap with learned knowledge",
                                     "Community popularity", "Continuity with recent study"],
                          "Weight": [25, 25, 20, 15, 15]})
        fw = px.bar(w, y="Signal", x="Weight", orientation="h", text="Weight", color_discrete_sequence=[TEAL])
        fw.update_traces(texttemplate="%{text}%", textposition="outside", marker_line_width=0, textfont_color=TEXT)
        fw.update_yaxes(categoryorder="array", categoryarray=w["Signal"][::-1].tolist(), title=None,
                        tickfont=dict(color="#fff"))
        fw.update_xaxes(range=[0, 32], title=None, showticklabels=False, showgrid=False)
        fw.update_layout(title="Recommendation score weights")
        st.plotly_chart(style_fig(fw, 280), use_container_width=True, config=PLOT_CFG)

        html('<h4 class="sec">Engineering problems I solved</h4>')
        bullets([
            "<b>Slow migration to a remote database.</b> Django’s <code>loaddata</code> saves one row at a time, "
            "which took close to an hour against a database on another continent. I wrote a bulk loader "
            "(<code>fast_loaddata</code>) that batches inserts per model, keeps primary keys and resets sequences: "
            "about 15,000 queries became 60.",
            "<b>Moving 7,784 records to production.</b> A one-click script migrates the local SQLite database to "
            "PostgreSQL and uploads 365 media files to Cloudinary.",
            "<b>Not breaking someone else’s data.</b> A guard command (<code>check_target_database</code>) refuses "
            "to import into any database that already holds another application’s tables.",
            "<b>A PostgreSQL-only bug.</b> Aggregating <code>MAX</code> over a boolean worked in SQLite but failed in "
            "PostgreSQL; found and fixed during migration.",
            "<b>AI with a fallback.</b> The assistant calls Qwen (<code>qwen-plus</code>) with a domain prompt, and "
            "falls back to built-in answers when no API key is set. Secrets live only in environment variables.",
        ])

    elif proj == "Mangowit":
        st.markdown("### Mangowit (青芒悟语), a health-education website")
        html('<p class="dim">Shanghai Collegiate Computer Application Competition, July 2024 to May 2025. Team '
             f'leader of 3. <a href="{MANGO_URL}" target="_blank">Visit the site</a>.</p>')
        html(tags(["Python", "Django", "Neo4j", "Render"], "t"))
        stats([("3", "people on the team, which I led"), ("350", "nodes in the Neo4j knowledge graph"),
               ("3", "quiz levels"), ("3rd prize", "Shanghai municipal round, June 2025")])
        html('<p class="lead">A sex-education website for teenagers, built as a full web product: content, a '
             'knowledge graph, quizzes, a community and a Q&amp;A assistant.</p>')
        spec([
            ("My role", "Designed the architecture, built the core modules and managed the team from idea to "
             "award."),
            ("Stack", "Django web app with a <code>Neo4j</code> graph database for the knowledge graph."),
            ("Knowledge graph", "350 nodes in Neo4j organising the site’s health-education content."),
            ("Features", "A 3-level quiz challenge, a community forum and a Q&amp;A assistant."),
            ("What carried forward", "The graph-modelling approach became the four-level knowledge graph in my "
             "graduation project."),
        ])
        gallery([("comp-venue.jpg", "With my teammates at the 17th Shanghai Collegiate Computer Application "
                  "Competition, 2025", "center 60%"),
                 ("comp-certificate.jpg", "Third Prize certificate for Mangowit (青芒悟语), June 2025")], cols=2)

    else:
        st.markdown("### Nestlé CEO Challenge: a KFC × MILO co-brand")
        html('<p class="dim">Marketing Innovation Track, March to June 2024. Five-person team mentored by Nestlé '
             'Professional. Placed Top 5.</p>')
        html('<p class="lead">I led the key-account research, benchmarking against the Ovaltine × McDonald’s '
             'co-brand, and the consumer survey of about 150 people that the proposal was built on.</p>')
        gallery([("nestle-team.jpg", "Presenting with my team at the Nestlé CEO Challenge, 2024", "center 30%"),
                 ("nestle-award.jpg", "Receiving the team’s certificate", "center 35%")], cols=2)
        st.markdown("#### The proposal")
        gallery([("nestle-slide-1.jpg", "Cover: a KFC × MILO co-branded menu and marketing plan"),
                 ("nestle-slide-11.jpg", "My survey results that the plan was built on"),
                 ("nestle-slide-7.jpg", "Christmas bundle with a RMB 3.99 MILO Dino blind-box upgrade"),
                 ("nestle-slide-8.jpg", "Cost analysis: RMB 41 set meal, 70%+ gross margin"),
                 ("nestle-slide-12.jpg", "Product, price, place and promotion"),
                 ("nestle-slide-13.jpg", "Sales target and launch timeline")], cols=3, ratio="16 / 9")
        stats([("~150", "people surveyed"), ("83%", "interested and willing to buy"),
               ("RMB 10–30", "most common budget"), ("Top 5", "final placing")])


# ================================================================ GROWTH MAP
with tab_growth:
    st.markdown("### Five skills, and where each one grew")
    html('<p class="dim">Each dot is an experience that used the skill. The line follows the skill into the next '
         'role.</p>')
    exps = ["Nestlé<br>2024/03", "Hero Esports<br>2024/04", "Mangowit<br>2024/07", "Ricoh<br>2025/07",
            "NIO<br>2025/10", "Graduation<br>2026"]
    lines = {
        "Data & SQL": {3: "Excel formulas", 4: "Trino / Spark SQL", 5: "Own data model"},
        "BI & visualisation": {3: "Power BI", 4: "20+ dashboards", 5: "ECharts graph"},
        "Development & AI": {2: "Django + Neo4j", 4: "LLM scoring", 5: "Recommender + LLM"},
        "Business insight": {0: "150-person survey", 1: "Sponsor reports", 3: "Sales KPIs", 4: "Conversion funnel"},
        "Working with people": {0: "5-person team", 1: "20+ clients", 2: "Team leader", 4: "HQ to store managers"},
    }
    g = go.Figure()
    for (name, pts), col in zip(lines.items(), [VIOLET, SKY, TEAL, AMBER, PINK]):
        xs = sorted(pts)
        g.add_trace(go.Scatter(
            x=[exps[i] for i in xs], y=[name] * len(xs), mode="lines+markers+text",
            line=dict(color=col, width=4), marker=dict(size=16, color=col, line=dict(color=BG, width=3)),
            text=[pts[i] for i in xs], textposition="bottom center", textfont=dict(size=12, color=TEXT),
            hovertemplate="%{y}<br>%{x}: %{text}<extra></extra>", showlegend=False))
    g.update_xaxes(categoryorder="array", categoryarray=exps, side="top", showgrid=False, tickfont=dict(color=SOFT),
                   range=[-0.6, 5.6])
    g.update_yaxes(categoryorder="array", categoryarray=list(lines)[::-1], tickfont=dict(size=13, color="#fff"))
    st.plotly_chart(style_fig(g, 480), use_container_width=True, config=PLOT_CFG)

    glass_grid([
        ("What changed", "From using data to designing it", "Excel lookups at Ricoh, warehouse SQL at NIO, then my own "
         "data model and a database migration for the graduation project."),
        ("What changed", "From reports to products", "Monthly reports became drill-down dashboards, then a scoring "
         "engine plugged into the company’s data platform."),
        ("Next", "Statistical modelling and ML", "The line that barely shows up in my work yet. It’s what the MSc is "
         "for."),
        ("Next", "Causal thinking", "Moving from what happened to what made it happen, as in the NIO top-performer "
         "study."),
    ])

# ================================================================ JOURNEY
with tab_journey:
    st.markdown("### Almost no gaps since 2024")
    tl = pd.DataFrame([
        dict(Item="Donghua University, BMgt", Kind="Education", Start="2022-09-01", End="2026-06-30",
             Note="Information Management & Information Systems, GPA 4.06/5.0"),
        dict(Item="NTU, MSc Business Analytics", Kind="Education", Start="2026-07-01", End="2027-12-31",
             Note="Nanyang Business School, expected Dec 2027"),
        dict(Item="Nestlé CEO Challenge", Kind="Project", Start="2024-03-01", End="2024-06-30",
             Note="KFC × MILO co-brand proposal, Top 5"),
        dict(Item="Hero Esports", Kind="Internship", Start="2024-04-01", End="2024-09-30",
             Note="Commercial Client Execution Intern"),
        dict(Item="Mangowit", Kind="Project", Start="2024-07-01", End="2025-05-31", Note="Team leader, 3rd prize"),
        dict(Item="Ricoh", Kind="Internship", Start="2025-07-01", End="2025-08-31",
             Note="Data Analyst Intern, Excel & Power BI"),
        dict(Item="NIO", Kind="Internship", Start="2025-10-01", End="2026-06-30",
             Note="Data Analyst Intern, BI, SQL, LLM scoring"),
        dict(Item="Dance heritage platform", Kind="Project", Start="2026-03-01", End="2026-06-30",
             Note="Graduation project, live on Render"),
    ])
    fig = px.timeline(tl, x_start="Start", x_end="End", y="Item", color="Kind",
                      color_discrete_map={"Education": AMBER, "Internship": VIOLET, "Project": TEAL},
                      hover_data={"Note": True, "Start": False, "End": False, "Kind": False, "Item": False})
    fig.update_yaxes(autorange="reversed", title=None, tickfont=dict(color="#fff"))
    fig.update_xaxes(title=None, dtick="M6", tickformat="%b %Y")
    fig.update_traces(marker_line_width=0, opacity=0.95)
    st.plotly_chart(style_fig(fig, 400), use_container_width=True, config=PLOT_CFG)

    chapters = [
        ("2024", "Research and people", "Ran a 150-person consumer survey for Nestlé and managed 20+ sponsor clients "
         "at Hero Esports. Numbers only matter when someone can act on them."),
        ("2025", "From Excel to the warehouse", "Ricoh: Excel KPI models and my first Power BI dashboards. NIO: SQL on "
         "Trino and Spark across the whole sales funnel, and dashboards for every level of the organisation."),
        ("2026", "AI meets the business", "At NIO, an LLM engine that scores 2,400+ reps’ test drives. In my graduation "
         "project, a deployed platform with a knowledge graph, a recommender and a Qwen-powered assistant."),
        ("2027", "Statistics and machine learning", "Filling in the modelling side at NTU, and looking for an "
         "internship to apply it."),
    ]
    html("".join(f'<div class="chapter"><div class="yr">{y}</div><div><h4>{t}</h4><p>{b}</p></div></div>'
                 for y, t, b in chapters))

# ================================================================ ABOUT
with tab_about:
    st.markdown("### Toolbox")
    html(tags(["SQL", "Trino", "Spark SQL", "MySQL", "PostgreSQL"], "v")
         + tags(["Power BI", "Tableau", "Excel", "ECharts"], "a")
         + tags(["Python", "Django", "Neo4j", "LLM APIs (Qwen)", "Prompt design"], "t")
         + tags(["ChatGPT", "Claude", "GitHub Copilot", "SPSS"], "p"))
    st.markdown("### Education")
    glass_grid([
        ("2026 to 2027", "Nanyang Technological University", "MSc in Business Analytics, Nanyang Business School. "
         "Expected December 2027."),
        ("2022 to 2026", "Donghua University", "Bachelor of Management in Information Management and Information "
         "Systems. GPA 4.06/5.0. Coursework in applied statistics, data mining and big data."),
    ])
    gallery([("grad.jpg", "Graduating from Donghua University, June 2026", "center 45%")], cols=1, ratio="21 / 9")
    st.markdown("### Beyond work")
    glass_grid([
        ("Dance", "Chinese ethnic and folk dance", "Level 11 in the China Dancers Association grading exam, and the "
         "subject of my graduation project."),
        ("Craft", "Photography and video", "I shoot and edit travel and daily-life vlogs."),
        ("Leadership", "Student organisations", "Deputy Director of Public Relations in my school’s student union, "
         "Organisational Officer in the university student union, and a member of the admissions media centre."),
    ], cols=3)
    st.write("")
    c1, c2 = st.columns(2, gap="medium")
    with c1:
        shot("club-1.jpg", "With the student organisation team at Donghua University")
    with c2:
        shot("club-2.jpg", "After a student event at Donghua University")

# ================================================================ CTA
html(
    f"""
<div class="cta glass">
  <h2>Let’s work together</h2>
  <p>I’m looking for a data or business analytics internship in Singapore: part-time from January 2027, full-time
  from 22 February to 31 August 2027.</p>
  <div class="btns"><a class="btn p" href="mailto:{EMAIL}">Email me</a>
  <a class="btn s" href="https://www.linkedin.com/in/ntu-xujie/" target="_blank">LinkedIn</a>
  <a class="btn s" href="https://github.com/chagou313" target="_blank">GitHub</a></div>
</div>
"""
)
