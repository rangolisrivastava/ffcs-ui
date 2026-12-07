import streamlit as st


def inject_pcb_styles() -> None:
    """Injects the exact Matte Silicon & PCB theme with copper current-flow hover gestures."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap');

        :root {
            --bg-canvas: #181C24;
            --bg-panel: #1F242E;
            --bg-panel-deep: #161A22;
            --theory-fill: #3D5663;
            --theory-border: #557384;
            --lab-fill: #4B4962;
            --lab-border: #666384;
            --copper: #B8845F;
            --copper-bright: #E2AE86;
            --copper-dim: rgba(184, 132, 95, 0.32);
            --sage-pill: #87AD92;
            --text-primary: #E6EAF0;
            --text-muted: #8E98A8;
            --grid-line: rgba(142, 152, 168, 0.16);
        }

        /* Hide default Streamlit chrome */
        #MainMenu, footer, header[data-testid="stHeader"] {
            background: transparent !important;
        }

        /* PCB Canvas: Dark micro-via dot matrix + subtle copper circuit traces */
        .stApp {
            background-color: var(--bg-canvas);
            background-image:
                radial-gradient(rgba(10, 13, 18, 0.85) 1.5px, transparent 1.5px),
                url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='420' height='420' viewBox='0 0 420 420'%3E%3Cg fill='none' stroke='%23B8845F' stroke-opacity='0.14' stroke-width='1.2'%3E%3Cpath d='M0 60 H120 L150 90 H280'/%3E%3Cpath d='M0 80 H100 L140 120 H240 L270 90 H420'/%3E%3Cpath d='M420 260 H300 L260 300 H140'/%3E%3Cpath d='M340 0 V90 L310 120 V220'/%3E%3Ccircle cx='280' cy='90' r='3' fill='%23B8845F' fill-opacity='0.22'/%3E%3Ccircle cx='140' cy='300' r='3' fill='%23B8845F' fill-opacity='0.22'/%3E%3Ccircle cx='310' cy='220' r='3' fill='%23B8845F' fill-opacity='0.22'/%3E%3C/g%3E%3C/svg%3E");
            background-size: 16px 16px, 420px 420px;
            color: var(--text-primary);
            font-family: 'Inter', sans-serif;
        }

        /* Left Silicon Control Panel */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #222833 0%, #1B2029 100%);
            border-right: 1px solid rgba(142, 152, 168, 0.2);
            box-shadow: 4px 0 20px rgba(0, 0, 0, 0.45);
        }

        /* Code-Syntax Section Headers */
        .code-header {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.08em;
            color: #9AA5B6;
            margin-top: 1.15rem;
            margin-bottom: 0.5rem;
        }

        /* Top Status Bar */
        .status-bar {
            display: flex;
            align-items: center;
            justify-content: space-between;
            background: linear-gradient(180deg, #242A35 0%, #1C212B 100%);
            border: 1px solid rgba(142, 152, 168, 0.22);
            border-radius: 8px;
            padding: 0.55rem 0.9rem;
            margin-bottom: 1.1rem;
            box-shadow: 0 4px 14px rgba(0, 0, 0, 0.35);
            font-family: 'JetBrains Mono', monospace;
        }

        .status-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            background: var(--sage-pill);
            color: #162019;
            padding: 0.28rem 0.85rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.05em;
            box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.25);
        }

        .clash-readout {
            font-size: 0.8rem;
            color: #9AA5B6;
            letter-spacing: 0.06em;
        }

        /* Folder-Style Variant Tabs */
        div[data-testid="stTabs"] button[role="tab"] {
            background: #1B2029;
            border: 1px solid rgba(142, 152, 168, 0.2);
            border-bottom: none;
            border-radius: 6px 6px 0 0;
            color: var(--text-muted);
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.82rem;
            padding: 0.45rem 1.1rem;
            margin-right: 4px;
            transition: color 0.2s ease, background 0.2s ease;
        }

        div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
            background: #232934;
            color: var(--text-primary);
            border-color: rgba(184, 132, 95, 0.45);
        }

        /* Brushed-Copper Riveted Primary Button */
        div.stButton > button[kind="primary"] {
            width: 100%;
            background: linear-gradient(180deg, #4B372B 0%, #2C211B 100%);
            color: #E2B996;
            border: 2px solid var(--copper);
            border-radius: 6px;
            font-family: 'JetBrains Mono', monospace;
            font-weight: 600;
            letter-spacing: 0.08em;
            padding: 0.65rem 1rem;
            box-shadow: inset 0 1px 0 rgba(255, 224, 196, 0.22), 0 4px 12px rgba(0, 0, 0, 0.45);
            transition: transform 0.12s ease, box-shadow 0.22s ease, border-color 0.22s ease;
        }

        div.stButton > button[kind="primary"]:hover {
            background: linear-gradient(180deg, #5B4233 0%, #35271F 100%);
            border-color: var(--copper-bright);
            color: #F4D2B5;
            box-shadow: 0 0 14px rgba(184, 132, 95, 0.35), inset 0 1px 0 rgba(255, 224, 196, 0.35);
        }

        div.stButton > button[kind="primary"]:active {
            transform: scale(0.98);
        }

        /* Weekly Timetable Silicon Board */
        .tt-grid-wrapper {
            background: linear-gradient(180deg, #232934 0%, #1B2029 100%);
            border: 1px solid rgba(142, 152, 168, 0.22);
            border-radius: 0 8px 8px 8px;
            padding: 1rem;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.45);
            overflow-x: auto;
        }

        .tt-table {
            width: 100%;
            border-collapse: separate;
            border-spacing: 8px;
            font-family: 'JetBrains Mono', monospace;
            table-layout: fixed;
        }

        .tt-table th {
            font-size: 0.74rem;
            color: #9AA5B6;
            font-weight: 600;
            padding: 0.35rem 0.2rem 0.6rem 0.2rem;
            text-align: center;
        }

        .tt-day-cell {
            font-size: 0.78rem;
            font-weight: 700;
            color: #9AA5B6;
            text-align: center;
            width: 52px;
        }

        .tt-empty {
            background: rgba(18, 22, 29, 0.55);
            border: 1px solid rgba(142, 152, 168, 0.14);
            border-radius: 6px;
            height: 74px;
        }

        /* ==============================================================
           IC MICROCHIP CARD + COPPER ELECTRICITY-PASSING HOVER GESTURE
           ============================================================== */
        @keyframes currentFlow {
            0%   { background-position: 0% 0%; }
            100% { background-position: 200% 0%; }
        }

        @keyframes traceSweep {
            0%   { left: -60%; opacity: 0; }
            30%  { opacity: 0.55; }
            100% { left: 130%; opacity: 0; }
        }

        .ic-chip {
            position: relative;
            border-radius: 6px;
            padding: 0.5rem 0.4rem;
            height: 74px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            cursor: pointer;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.08);
            transition: transform 0.2s ease, border-color 0.22s ease, box-shadow 0.22s ease;
            overflow: hidden;
        }

        .ic-chip.theory {
            background: linear-gradient(180deg, #435D6B 0%, #344A56 100%);
            border: 1.5px solid var(--theory-border);
        }

        .ic-chip.lab {
            background: linear-gradient(180deg, #53516C 0%, #413F57 100%);
            border: 1.5px solid var(--lab-border);
        }

        /* Top & bottom copper IC contact pins */
        .ic-chip::before,
        .ic-chip::after {
            content: "";
            position: absolute;
            left: 10%;
            right: 10%;
            height: 3px;
            background-image: repeating-linear-gradient(
                90deg,
                rgba(184, 132, 95, 0.65) 0px,
                rgba(184, 132, 95, 0.65) 3px,
                transparent 3px,
                transparent 7px
            );
            background-size: 200% 100%;
            transition: opacity 0.2s ease;
        }

        .ic-chip::before { top: 0; }
        .ic-chip::after  { bottom: 0; }

        /* Corner copper status LED dot (top-right) */
        .ic-slot::after {
            content: "";
            position: absolute;
            top: 7px;
            right: 7px;
            width: 5px;
            height: 5px;
            border-radius: 50%;
            background: var(--copper);
            box-shadow: 0 0 4px rgba(184, 132, 95, 0.4);
            transition: background 0.2s ease, box-shadow 0.2s ease;
        }

        /* Hover: subtle lift + electricity current flowing along pins + copper sweep */
        .ic-chip:hover {
            transform: translateY(-2px);
            border-color: var(--copper-bright);
            box-shadow: 0 6px 16px rgba(0, 0, 0, 0.55), 0 0 12px rgba(184, 132, 95, 0.28);
        }

        .ic-chip:hover::before,
        .ic-chip:hover::after {
            background-image: repeating-linear-gradient(
                90deg,
                #E2AE86 0px,
                #F5CFAF 3px,
                transparent 3px,
                transparent 7px
            );
            animation: currentFlow 0.9s linear infinite;
        }

        .ic-chip:hover .ic-slot::after {
            background: #F5CFAF;
            box-shadow: 0 0 8px #E2AE86;
        }

        .ic-slot {
            font-size: 0.68rem;
            color: #D7DEE8;
            font-weight: 600;
            letter-spacing: 0.04em;
        }

        .ic-code {
            font-size: 0.76rem;
            font-weight: 700;
            color: #FFFFFF;
            margin-top: 2px;
        }

        .ic-meta {
            font-size: 0.62rem;
            color: #BCC6D4;
            margin-top: 1px;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
            max-width: 100%;
        }

        /* Copper-Framed Mini Execution Trace Card */
        .trace-card {
            background: linear-gradient(180deg, #1E232C 0%, #151920 100%);
            border: 1.5px solid var(--copper);
            border-radius: 8px;
            padding: 0.85rem 1.1rem;
            margin-top: 1.1rem;
            box-shadow: 0 6px 18px rgba(0, 0, 0, 0.5), inset 0 1px 0 rgba(226, 174, 134, 0.2);
            font-family: 'JetBrains Mono', monospace;
        }

        .trace-title {
            font-size: 0.74rem;
            color: #D8DFE9;
            letter-spacing: 0.08em;
            margin-bottom: 0.45rem;
            padding-bottom: 0.35rem;
            border-bottom: 1px solid rgba(184, 132, 95, 0.25);
        }

        .trace-body {
            font-size: 0.78rem;
            color: #BCC6D4;
            line-height: 1.5;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )