"""Theme styles for the Streamlit interface."""

import streamlit as st


def apply_styles(theme: str = "Light", text_size: str = "Standard", density: str = "Balanced") -> None:
    """Apply a consistent, accessible Teal & White theme."""
    if theme == "Dark":
        palette = {
            "bg": "#14221F", "card": "#1D302B", "ink": "#EDF5F0",
            "muted": "#C0D0C8", "teal": "#70C5B7", "soft": "#29483F",
            "border": "#39564D", "header": "rgba(20, 34, 31, .94)",
            "success_bg": "#29483F", "success_ink": "#D5F2E6",
            "warning_bg": "#423A28", "warning_ink": "#F0D9A8",
            # Light teal is used for accents on dark surfaces, so the primary
            # action uses dark ink on that teal instead of white (8.01:1).
            "primary_ink": "#14221F", "primary_hover": "#8FD3C7",
            "brand": "#70C5B7",
            # Interactive control boundaries need 3:1 against both the card
            # and page surfaces; decorative card borders stay lighter.
            "control_border": "#66857A",
        }
    else:
        palette = {
            "bg": "#F4F7F2", "card": "#FFFFFF", "ink": "#20352F",
            "muted": "#52685F", "teal": "#167C80", "soft": "#DDEEE8",
            "border": "#D7E3DB", "header": "rgba(244, 247, 242, .94)",
            "success_bg": "#E1F2E9", "success_ink": "#17654E",
            "warning_bg": "#F7EEDB", "warning_ink": "#72551F",
            # White on #167C80 is 4.91:1; the brand mark needs a slightly
            # darker teal to pass 4.5:1 on the soft background (4.92:1).
            "primary_ink": "#FFFFFF", "primary_hover": "#0F686B",
            "brand": "#146F73",
            "control_border": "#6B7F75",
        }
    font_size = "1.05rem" if text_size == "Large" else "1rem"
    # Streamlit's header is 3.75rem tall and overlays the top of the page.
    # Keep the first content block fully below it at every breakpoint.
    top_padding = (
        "calc(3.75rem + .55rem)" if density == "Compact" else "calc(3.75rem + .9rem)"
    )
    card_padding = ".72rem" if density == "Compact" else "1rem"
    st.markdown(
        f"""
        <style>
        :root {{
            --app-bg: {palette['bg']}; --app-card: {palette['card']};
            --app-ink: {palette['ink']}; --app-muted: {palette['muted']};
            --app-teal: {palette['teal']}; --app-soft: {palette['soft']};
            --app-border: {palette['border']}; --app-font-size: {font_size};
            --app-card-padding: {card_padding};
            --app-success-bg: {palette['success_bg']}; --app-success-ink: {palette['success_ink']};
            --app-warning-bg: {palette['warning_bg']}; --app-warning-ink: {palette['warning_ink']};
            --app-primary-ink: {palette['primary_ink']}; --app-primary-hover: {palette['primary_hover']};
            --app-brand: {palette['brand']}; --app-control-border: {palette['control_border']};
            --app-header-height: 3.75rem;
        }}
        .stApp, [data-testid="stAppViewContainer"] {{ background: var(--app-bg); color: var(--app-ink); font-size: var(--app-font-size); }}
        [data-testid="stHeader"] {{ background: {palette['header']}; }}
        section[data-testid="stSidebar"] {{ background: var(--app-bg); border-right: 1px solid var(--app-border); }}
        .block-container {{ max-width: min(1880px, 96vw); width: 100%; padding-top: {top_padding}; padding-bottom: 3.2rem; }}
        body, button, input, textarea, select {{ font-family: Inter, "Segoe UI", "Noto Sans", Arial, sans-serif; }}
        h1, h2, h3, h4 {{ color: var(--app-ink); letter-spacing: -.025em; }}
        h1 {{ font-weight: 780; line-height: 1.1; }}
        h2, h3 {{ font-weight: 720; }}
        .app-eyebrow {{ color: var(--app-teal); font-size: .75rem; font-weight: 800; letter-spacing: .14em; text-transform: uppercase; margin-bottom: .35rem; }}
        .dashboard-welcome {{ color: var(--app-ink); font-size: clamp(2rem, 3.2vw, 3rem); font-weight: 780; line-height: 1.08; letter-spacing: -.04em; margin: .15rem 0 .65rem; }}
        .last-visit-chip {{ display: inline-flex; gap: .55rem; align-items: center; padding: .65rem .9rem; margin: .3rem 0 .7rem; border: 1px solid var(--app-border); border-radius: 999px; background: var(--app-card); color: var(--app-muted); font-size: .9rem; }}
        .visit-dot {{ width: .55rem; height: .55rem; border-radius: 50%; display: inline-block; background: var(--app-teal); box-shadow: 0 0 0 4px var(--app-soft); }}
        .storage-pill {{ display: inline-block; font-size: .78rem; font-weight: 750; padding: .35rem .7rem; border-radius: 999px; }}
        .storage-pill-on {{ color: var(--app-success-ink); background: var(--app-success-bg); }}
        .storage-pill-off {{ color: var(--app-warning-ink); background: var(--app-warning-bg); }}
        .app-header-mark {{ display:flex; justify-content:center; align-items:center; gap:.75rem; min-height:4rem; border-radius:16px; background:var(--app-soft); color:var(--app-brand); font-weight:850; letter-spacing:.12em; font-size:.72rem; }}
        .app-header-mark-leaf {{ font-size:2rem; line-height:1; }}
        .overview-metric-card {{ height:100%; min-height:112px; padding:.75rem 1rem; border:1px solid var(--app-border); border-radius:17px; background:var(--app-card); }}
        .overview-metric-card [data-testid='stMetric'] {{ padding:.1rem 0; }}
        .factor-tile-score {{ font-size:1.55rem; color:var(--app-teal); font-weight:820; letter-spacing:-.03em; margin-top:.15rem; }}
        .donut-panel {{ min-height:190px; height:100%; padding:1.1rem; border:1px solid var(--app-border); border-radius:18px; background:var(--app-card); }}
        .donut-title {{ color:var(--app-ink); font-size:1rem; font-weight:760; margin-bottom:1rem; }}
        .donut-layout {{ display:flex; align-items:center; justify-content:space-around; gap:1rem; flex-wrap:wrap; }}
        .donut-ring {{ width:144px; height:144px; border-radius:50%; display:grid; place-items:center; flex:0 0 auto; }}
        .donut-hole {{ width:96px; height:96px; border-radius:50%; background:var(--app-card); display:flex; flex-direction:column; align-items:center; justify-content:center; color:var(--app-ink); }}
        .donut-hole strong {{ font-size:1.4rem; line-height:1.2; }}
        .donut-hole span {{ font-size:.72rem; color:var(--app-muted); }}
        .donut-legend {{ min-width:140px; flex:1; }}
        .donut-legend-row {{ display:flex; align-items:center; gap:.45rem; color:var(--app-muted); font-size:.8rem; padding:.28rem 0; }}
        .donut-legend-row strong {{ margin-left:auto; color:var(--app-ink); }}
        .donut-dot {{ width:.6rem; height:.6rem; border-radius:50%; display:inline-block; flex:0 0 auto; }}
        .donut-empty {{ display:flex; min-height:120px; justify-content:center; align-items:center; color:var(--app-muted); }}
        .history-onboarding {{ padding:2rem; max-width:860px; border:1px solid var(--app-border); border-radius:22px; background:var(--app-card); box-shadow:0 12px 34px rgba(32,53,47,.06); }}
        .history-onboarding h2 {{ margin:.6rem 0; color:var(--app-ink); }}
        .history-onboarding p {{ color:var(--app-muted); line-height:1.7; }}
        .history-onboarding-icon {{ display:grid; place-items:center; width:3.2rem; height:3.2rem; border-radius:16px; background:var(--app-soft); color:var(--app-teal); font-size:1.8rem; }}
        .history-steps {{ margin-top:1rem; color:var(--app-ink); line-height:2.4; }}
        .history-steps span {{ display:inline-grid; place-items:center; width:1.7rem; height:1.7rem; border-radius:50%; background:var(--app-soft); color:var(--app-teal); font-weight:800; margin-right:.5rem; }}
        .app-lead {{ color: var(--app-muted); line-height: 1.65; max-width: 800px; margin-top: -.3rem; margin-bottom: 1rem; }}
        .app-muted {{ color: var(--app-muted); line-height: 1.55; }}
        .app-section-kicker {{ color: var(--app-teal); font-size: .72rem; font-weight: 800; letter-spacing: .12em; text-transform: uppercase; }}
        .app-result-card {{ border: 1px solid var(--app-border); border-radius: 18px; padding: 1.15rem; background: var(--app-card); min-height: 100%; }}
        .app-result-section {{ color: var(--app-ink); font-weight: 760; letter-spacing: -.015em; margin: .35rem 0 .65rem; }}
        .app-result-card [data-testid="stMetricValue"] {{ overflow-wrap: anywhere; }}
        .app-next-step p {{ line-height: 1.6; }}
        .app-result-card p {{ color: var(--app-muted); line-height: 1.55; }}
        .app-next-step {{ border: 1px solid var(--app-border); border-left: 4px solid var(--app-teal); border-radius: 15px; padding: 1rem 1.15rem; margin: .75rem 0; background: var(--app-soft); animation: appFadeUp .28s ease both; }}
        .app-next-step h4 {{ margin: .35rem 0 .45rem; color: var(--app-ink); }}
        .app-next-step p {{ color: var(--app-muted); margin: 0; line-height: 1.6; }}
        .app-section-kicker {{ color: var(--app-teal); font-size: .72rem; font-weight: 800; letter-spacing: .12em; text-transform: uppercase; margin-bottom: .35rem; }}
        .app-recommendation {{ border-left: 3px solid var(--app-teal); padding: .2rem 0 .2rem .85rem; margin: .5rem 0 1rem; }}
        .result-level {{ color: var(--app-teal); font-size: clamp(1.8rem, 3.2vw, 2.45rem); line-height: 1.15; font-weight: 820; letter-spacing: -.025em; margin: .15rem 0 .4rem; }}
        div[data-testid="stVerticalBlockBorderWrapper"] {{ border-color: var(--app-border); border-radius: 17px; background: var(--app-card); }}
        div[data-testid="stMetric"] {{ background: transparent; border: 0; border-radius: 0; padding: .25rem .35rem; }}
        [data-testid="stMetricLabel"] p {{ color: var(--app-muted); font-weight: 650; }}
        [data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p,
        [data-testid="stMetricLabel"] .stMarkdownEllipsis {{ white-space: normal !important; overflow: visible !important; text-overflow: clip !important; overflow-wrap: anywhere; }}
        div[data-testid="stMetricValue"] {{ color: var(--app-ink); font-weight: 780; }}
        div.stButton > button, div.stDownloadButton > button {{ border-radius: 11px; min-height: 2.7rem; font-weight: 680; border-color: var(--app-control-border); background: var(--app-card); color: var(--app-ink); }}
        div.stButton > button[kind="primary"] {{ background: var(--app-teal); border-color: var(--app-teal); color: var(--app-primary-ink); }}
        div.stButton > button[kind="primary"]:hover {{ background: var(--app-primary-hover); border-color: var(--app-primary-hover); color: var(--app-primary-ink); }}
        div.stButton > button:hover, div.stDownloadButton > button:hover {{ border-color: var(--app-teal); }}
        div[data-baseweb="select"] > div {{ border-radius: 10px; border-color: var(--app-control-border); background: var(--app-card); color: var(--app-ink); }}
        div[data-baseweb="select"] input, div[data-baseweb="select"] span {{ color: var(--app-ink); }}
        div[data-baseweb="popover"], div[data-baseweb="menu"] {{ background: var(--app-card); color: var(--app-ink); }}
        div[data-baseweb="popover"] li, div[data-baseweb="popover"] [role="option"],
        div[data-baseweb="menu"] li, div[data-baseweb="menu"] [role="option"] {{ color: var(--app-ink); }}
        div[data-baseweb="popover"] [role="option"]:hover, div[data-baseweb="popover"] [aria-selected="true"] {{ background: var(--app-soft); }}
        /* Streamlit 1.68 renders selects with React Aria rather than BaseWeb. */
        [data-testid="stSelectbox"] [role="group"] {{ background: var(--app-card); border-color: var(--app-control-border); color: var(--app-ink); }}
        [data-testid="stSelectbox"] input[role="combobox"] {{ color: var(--app-ink) !important; }}
        [data-testid="stSelectbox"] input[role="combobox"]::placeholder {{ color: var(--app-muted) !important; opacity: 1; }}
        [data-testid="stSelectbox"] button {{ color: var(--app-ink) !important; }}
        div:has(> [role="listbox"]) {{ background: var(--app-card) !important; border: 1px solid var(--app-border) !important; color: var(--app-ink) !important; }}
        [role="listbox"] {{ background: var(--app-card) !important; color: var(--app-ink) !important; }}
        [role="option"] {{ color: var(--app-ink) !important; }}
        [role="option"]:hover, [role="option"][data-focused="true"], [role="option"][aria-selected="true"] {{ background: var(--app-soft) !important; color: var(--app-ink) !important; }}
        [data-testid="stWidgetLabel"] p, label {{ color: var(--app-ink); }}
        [data-testid="stTooltipHoverTarget"] button, [data-testid="stTooltipIcon"] {{ color: var(--app-muted) !important; }}
        [data-testid="stSidebarCollapseButton"] button, [data-testid="stSidebarCollapseButton"],
        [data-testid="stExpandSidebarButton"], [data-testid="stMainMenuButton"] {{ color: var(--app-ink) !important; }}
        [data-testid="stSidebarCollapseButton"] [data-testid="stIconMaterial"],
        [data-testid="stSidebarHeader"] [data-testid="stIconMaterial"],
        [data-testid="stExpandSidebarButton"] [data-testid="stIconMaterial"],
        [data-testid="stMainMenuButton"] [data-testid="stIconMaterial"] {{ color: var(--app-ink) !important; }}
        div[data-testid="stProgressBar"] > div > div {{ background: var(--app-teal); border-radius: 999px; }}
        div[data-testid="stProgressBar"] > div {{ background: var(--app-soft); border-radius: 999px; }}
        div[data-testid="stTabs"] [role="tab"] {{ font-weight: 760; padding: .9rem 1rem; border-radius: 12px 12px 0 0; transition: background .18s ease, color .18s ease, border-color .18s ease; color: var(--app-ink); }}
        div[data-testid="stTabs"] [role="tab"] p {{ color: var(--app-ink); }}
        div[data-testid="stTabs"] [role="tab"][aria-selected="true"] {{ color: var(--app-teal); border-bottom: 3px solid var(--app-teal); }}
        div[data-testid="stTabs"] [role="tab"][aria-selected="true"] p {{ color: var(--app-teal); }}
        div[data-testid="stTabs"] [data-baseweb="tab-panel"] {{ animation: appFadeUp .22s ease both; }}
        div[data-testid="stImage"] img {{ border-radius: 18px; }}
        div[data-testid="stExpander"] {{ border: 1px solid var(--app-control-border); border-radius: 13px; overflow: hidden; background: var(--app-card); }}
        div[data-testid="stExpander"] summary {{ background: var(--app-card) !important; }}
        div[data-testid="stExpander"] summary:hover {{ background: var(--app-soft) !important; }}
        div[data-testid="stExpander"] summary, div[data-testid="stExpander"] summary p {{ color: var(--app-ink); }}
        div[data-testid="stExpander"] [data-testid="stIconMaterial"] {{ color: var(--app-muted) !important; }}
        div[data-testid="stAlert"] {{ border-radius: 12px; background: var(--app-card); border: 1px solid var(--app-border); color: var(--app-ink); }}
        div[data-testid="stAlertContainer"] {{ background: var(--app-card) !important; border: 1px solid var(--app-border) !important; border-left: 4px solid var(--app-teal) !important; border-radius: 12px !important; color: var(--app-ink) !important; }}
        div[data-testid="stAlert"] p, div[data-testid="stAlert"] span,
        div[data-testid="stAlertContainer"] p, div[data-testid="stAlertContainer"] span,
        div[data-testid="stAlertContainer"] [data-testid="stMarkdownContainer"] {{ color: var(--app-ink) !important; }}
        div[data-testid="stAlertContainer"] [data-testid="stIconMaterial"] {{ color: var(--app-teal) !important; }}
        [data-testid="stVegaLiteChart"] svg text {{ fill: var(--app-ink) !important; }}
        [data-testid="stVegaLiteChart"] .role-axis-grid line {{ stroke: var(--app-border) !important; }}
        [data-testid="stVegaLiteChart"] .role-axis-domain {{ stroke: var(--app-border) !important; }}
        .stCaption, [data-testid="stCaptionContainer"] {{ color: var(--app-muted); }}
        a {{ color: var(--app-teal); }}
        *:focus-visible {{ outline: 3px solid var(--app-teal) !important; outline-offset: 2px !important; }}
        button:focus-visible, input:focus-visible, [role="combobox"]:focus-visible {{ outline: 3px solid var(--app-teal) !important; outline-offset: 3px !important; }}
        @keyframes appFadeUp {{ from {{ opacity: 0; transform: translateY(7px); }} to {{ opacity: 1; transform: translateY(0); }} }}
        div[data-testid="stVerticalBlockBorderWrapper"] {{ transition: border-color .18s ease, box-shadow .18s ease, transform .18s ease; }}
        div.stButton > button, div.stDownloadButton > button {{ transition: transform .16s ease, box-shadow .16s ease, background .16s ease, border-color .16s ease; }}
        div.stButton > button:hover, div.stDownloadButton > button:hover {{ transform: translateY(-1px); box-shadow: 0 5px 16px rgba(22,124,128,.10); }}
        [data-testid="stForm"] {{ border: 1px solid var(--app-border); border-radius: 16px; padding: 1rem; background: var(--app-card); }}
        @media (min-width: 1700px) {{ .block-container {{ max-width: min(2040px, 97vw); }} }}
        @media (max-width: 1100px) {{ .block-container {{ max-width: 100%; padding-left: 1.4rem; padding-right: 1.4rem; }} div[data-testid="column"] {{ min-width: 0 !important; }} }}
        @media (max-width: 900px) {{
            .block-container {{ padding-left: 1.1rem; padding-right: 1.1rem; }}
            div[data-testid="stHorizontalBlock"] {{ flex-wrap: wrap !important; gap: .75rem !important; }}
            div[data-testid="column"] {{ flex: 1 1 calc(50% - .75rem) !important; min-width: calc(50% - .75rem) !important; }}
            .app-header-mark {{ min-height: 3.3rem; }}
        }}
        @media (max-width: 600px) {{
            .block-container {{ padding: calc(var(--app-header-height) + .55rem) .8rem 2rem; }}
            h1 {{ font-size: 1.75rem !important; }} h2 {{ font-size: 1.4rem !important; }} h3 {{ font-size: 1.15rem !important; }}
            .dashboard-welcome {{ font-size: clamp(1.7rem, 8vw, 2.25rem); }}
            div[data-testid="stHorizontalBlock"] {{ gap: .55rem !important; }}
            div[data-testid="column"] {{ flex: 1 1 100% !important; min-width: 100% !important; width: 100% !important; }}
            div[data-testid="stTabs"] [role="tablist"] {{ overflow-x: auto !important; flex-wrap: nowrap !important; scrollbar-width: thin; }}
            div[data-testid="stTabs"] [role="tab"] {{ white-space: nowrap; padding: .65rem .75rem; font-size: .85rem; }}
            .app-result-card {{ padding: .9rem; }} .donut-layout {{ justify-content:flex-start; }} .donut-ring {{ width:120px; height:120px; }} .donut-hole {{ width:80px; height:80px; }} .history-onboarding {{ padding:1.2rem; }}
            [data-testid="stDataFrame"] {{ overflow-x: auto; }}
        }}
        @media (prefers-reduced-motion: reduce) {{
            *, *::before, *::after {{ scroll-behavior: auto !important; animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
