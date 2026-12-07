from typing import Dict, List, Tuple
import requests
import streamlit as st

from styles import inject_pcb_styles

BACKEND_URL = "http://127.0.0.1:8000"

DAYS = ["MON", "TUE", "WED", "THU", "FRI"]
PERIOD_LABELS = [
    "08:00",
    "09:00",
    "10:00",
    "11:00",
    "12:00",
    "14:00",
    "15:00",
    "16:00",
    "17:00",
    "18:00",
]

# Slot-to-grid mapping for rendering the Mon-Fri microchip matrix
SLOT_TIME_BLOCKS: Dict[str, List[Tuple[str, int]]] = {
    "A1": [("MON", 0), ("WED", 1)], "TA1": [("FRI", 2)],
    "B1": [("TUE", 0), ("THU", 1)], "TB1": [("MON", 2)],
    "C1": [("WED", 0), ("FRI", 1)], "TC1": [("TUE", 2)],
    "D1": [("THU", 0), ("MON", 1)], "TD1": [("WED", 2)],
    "E1": [("FRI", 0), ("TUE", 1)], "TE1": [("THU", 2)],
    "F1": [("MON", 3), ("WED", 3)], "TF1": [("FRI", 3)],
    "G1": [("TUE", 3), ("THU", 3)], "TG1": [("MON", 4)],
    "A2": [("MON", 5), ("WED", 6)], "TA2": [("FRI", 7)],
    "B2": [("TUE", 5), ("THU", 6)], "TB2": [("MON", 7)],
    "C2": [("WED", 5), ("FRI", 6)], "TC2": [("TUE", 7)],
    "D2": [("THU", 5), ("MON", 6)], "TD2": [("WED", 7)],
    "E2": [("FRI", 5), ("TUE", 6)], "TE2": [("THU", 7)],
    "F2": [("MON", 8), ("WED", 8)], "TF2": [("FRI", 8)],
    "G2": [("TUE", 8), ("THU", 8)], "TG2": [("MON", 9)],
    "L1": [("MON", 0)], "L2": [("MON", 1)], "L3": [("MON", 2)], "L4": [("MON", 3)], "L5": [("MON", 4)],
    "L7": [("TUE", 0)], "L8": [("TUE", 1)], "L9": [("TUE", 2)], "L10": [("TUE", 3)], "L11": [("TUE", 4)],
    "L13": [("WED", 0)], "L14": [("WED", 1)], "L15": [("WED", 2)], "L16": [("WED", 3)], "L17": [("WED", 4)],
    "L19": [("THU", 0)], "L20": [("THU", 1)], "L21": [("THU", 2)], "L22": [("THU", 3)], "L23": [("THU", 4)],
    "L25": [("FRI", 0)], "L26": [("FRI", 1)], "L27": [("FRI", 2)], "L28": [("FRI", 3)], "L29": [("FRI", 4)],
    "L31": [("MON", 5)], "L32": [("MON", 6)], "L33": [("MON", 7)], "L34": [("MON", 8)], "L35": [("MON", 9)],
    "L37": [("TUE", 5)], "L38": [("TUE", 6)], "L39": [("TUE", 7)], "L40": [("TUE", 8)], "L41": [("TUE", 9)],
    "L43": [("WED", 5)], "L44": [("WED", 6)], "L45": [("WED", 7)], "L46": [("WED", 8)], "L47": [("WED", 9)],
    "L49": [("THU", 5)], "L50": [("THU", 6)], "L51": [("THU", 7)], "L52": [("THU", 8)], "L53": [("THU", 9)],
    "L55": [("FRI", 5)], "L56": [("FRI", 6)], "L57": [("FRI", 7)], "L58": [("FRI", 8)], "L59": [("FRI", 9)],
}


def fetch_sample_offerings() -> List[dict]:
    resp = requests.get(f"{BACKEND_URL}/sample-data", timeout=5)
    resp.raise_for_status()
    return resp.json()


def render_timetable_grid(selected_offerings: List[dict]) -> str:
    """Builds the Mon-Fri HTML timetable grid with IC microchip course blocks."""
    grid: Dict[Tuple[str, int], dict] = {}
    for offering in selected_offerings:
        for slot in offering["slots"]:
            for day, period in SLOT_TIME_BLOCKS.get(slot, []):
                grid[(day, period)] = {
                    "slot": slot,
                    "course_code": offering["course_code"],
                    "faculty": offering["faculty"],
                    "venue": offering["venue"],
                    "tier": offering["faculty_tier"],
                    "is_lab": slot.startswith("L") or offering["course_type"] == "LAB",
                }

    headers = "<th>DAY</th>" + "".join(f"<th>{p}</th>" for p in PERIOD_LABELS)
    rows_html = ""

    for day in DAYS:
        cells = f'<td class="tt-day-cell">{day}</td>'
        for p_idx in range(len(PERIOD_LABELS)):
            item = grid.get((day, p_idx))
            if item:
                chip_cls = "lab" if item["is_lab"] else "theory"
                cells += (
                    f'<td>'
                    f'<div class="ic-chip {chip_cls}" title="{item["course_code"]} | {item["faculty"]} | Venue: {item["venue"]} | T{item["tier"]}">'
                    f'<div class="ic-slot">[{item["slot"]}]</div>'
                    f'<div class="ic-code">{item["course_code"]}</div>'
                    f'<div class="ic-meta">{item["venue"]} · T{item["tier"]}</div>'
                    f'</div>'
                    f'</td>'
                )
            else:
                cells += '<td><div class="tt-empty"></div></td>'
        rows_html += f"<tr>{cells}</tr>"

    return (
        '<div class="tt-grid-wrapper">'
        '<table class="tt-table">'
        f"<thead><tr>{headers}</tr></thead>"
        f"<tbody>{rows_html}</tbody>"
        "</table>"
        "</div>"
    )


def main() -> None:
    st.set_page_config(
        page_title="VIT FFCS Master Timetable Studio",
        page_icon="⚡",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    inject_pcb_styles()

    # Load sample catalog from FastAPI once
    if "offerings" not in st.session_state:
        try:
            st.session_state["offerings"] = fetch_sample_offerings()
            st.session_state["backend_online"] = True
        except requests.RequestException:
            st.session_state["offerings"] = []
            st.session_state["backend_online"] = False

    offerings: List[dict] = st.session_state["offerings"]

    # -----------------------------------------------------------------------
    # LEFT SIDEBAR: 4 Code-Syntax Input Sections
    # -----------------------------------------------------------------------
    with st.sidebar:
        st.markdown("### ⚡ FFCS STUDIO")
        st.caption("Deterministic Rule-Based Engine")

        if not st.session_state["backend_online"]:
            st.error(
                "Backend offline at `127.0.0.1:8000`. "
                "Start `uvicorn api:app --reload` in `vit-ffcs-backend` and refresh."
            )
            if st.button("Retry Connection"):
                st.session_state.pop("offerings", None)
                st.rerun()
            return

        # // 01_SUBJECT_PRIORITY
        st.markdown('<div class="code-header">// 01_SUBJECT_PRIORITY</div>', unsafe_allow_html=True)
        unique_courses = sorted({o["course_code"] for o in offerings})
        selected_codes = st.multiselect(
            "Select & order courses (highest priority first)",
            options=unique_courses,
            default=unique_courses,
            label_visibility="collapsed",
        )

        # // 02_FACULTY_TIERS
        st.markdown('<div class="code-header">// 02_FACULTY_TIERS</div>', unsafe_allow_html=True)
        tier_map = {"T1": 1, "T2": 2, "T3": 3}
        reverse_tier = {1: "T1", 2: "T2", 3: "T3"}

        filtered_offerings: List[dict] = []
        with st.expander("Assign Faculty Tiers (T1 / T2 / T3)", expanded=False):
            for idx, o in enumerate(offerings):
                if o["course_code"] not in selected_codes:
                    continue
                slot_str = "+".join(o["slots"])
                chosen = st.radio(
                    f"**{o['course_code']}** — {o['faculty']} (`{slot_str}`, {o['venue']})",
                    options=["T1", "T2", "T3"],
                    index=o["faculty_tier"] - 1,
                    horizontal=True,
                    key=f"tier_{idx}",
                )
                updated = dict(o)
                updated["faculty_tier"] = tier_map[chosen]
                filtered_offerings.append(updated)

        if not filtered_offerings:
            filtered_offerings = [o for o in offerings if o["course_code"] in selected_codes]

        # // 03_HARD_CONSTRAINTS
        st.markdown('<div class="code-header">// 03_HARD_CONSTRAINTS</div>', unsafe_allow_html=True)
        st.checkbox("Zero Slot Clashes (Locked)", value=True, disabled=True)
        prevent_double_cat = st.toggle("Prevent Double-CAT", value=True)
        avoid_8am = st.toggle("Avoid 8:00 AM", value=False)
        cutoff_5pm = st.toggle("5:00 PM Cutoff", value=False)
        credit_range = st.slider("Credit Bounds", min_value=10, max_value=27, value=(16, 27))

        # // 04_OPTIMIZATION_RANK
        st.markdown('<div class="code-header">// 04_OPTIMIZATION_RANK</div>', unsafe_allow_html=True)
        goal_labels = {
            "01_FACULTY": "faculty",
            "02_COMFORT": "comfort",
            "03_COMMUTE": "commute",
        }
        options = list(goal_labels.keys())
        g1 = st.selectbox("1st Priority (50% weight)", options, index=0)
        rem1 = [o for o in options if o != g1]
        g2 = st.selectbox("2nd Priority (30% weight)", rem1, index=0)
        g3 = [o for o in rem1 if o != g2][0]
        st.caption(f"3rd Priority (20% weight): `{g3}`")

        st.markdown("<br>", unsafe_allow_html=True)
        generate_clicked = st.button("GENERATE TIMETABLES", type="primary")

    # -----------------------------------------------------------------------
    # MAIN CANVAS: Status Bar + Variant Tabs + Microchip Grid + Trace Card
    # -----------------------------------------------------------------------
    st.markdown(
        """
        <div class="status-bar">
            <div class="status-pill">● ENGINE: DETERMINISTIC</div>
            <div class="clash-readout">0 CLASHES DETECTED · SOLID RULE ENGINE v1.0</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if generate_clicked:
        if not filtered_offerings:
            st.warning("Select at least one course in `// 01_SUBJECT_PRIORITY`.")
        else:
            payload = {
                "offerings": filtered_offerings,
                "subject_priority": selected_codes,
                "constraints": {
                    "min_credits": float(credit_range[0]),
                    "max_credits": float(credit_range[1]),
                    "prevent_double_cat": prevent_double_cat,
                    "avoid_8am": avoid_8am,
                    "cutoff_5pm": cutoff_5pm,
                    "blocked_slots": [],
                },
                "goal_priority_order": [goal_labels[g1], goal_labels[g2], goal_labels[g3]],
                "max_variants": 3,
            }
            try:
                resp = requests.post(f"{BACKEND_URL}/generate", json=payload, timeout=10)
                resp.raise_for_status()
                st.session_state["last_result"] = resp.json()
            except requests.RequestException as exc:
                st.error(f"API Request failed: {exc}")

    result = st.session_state.get("last_result")

    if not result:
        st.info(
            "Configure your courses, faculty tiers, and constraints in the left silicon panel, "
            "then click **GENERATE TIMETABLES** to run the deterministic engine."
        )
        return

    variants = result.get("variants", [])
    if not variants:
        st.warning(result.get("message", "No valid timetables found."))
        return

    tab_labels = [f"Option #{v['rank']}  ({v['total_score']} pts)" for v in variants]
    tabs = st.tabs(tab_labels)

    for tab, variant in zip(tabs, variants):
        with tab:
            # Weekly Microchip Grid
            st.markdown(render_timetable_grid(variant["selected_offerings"]), unsafe_allow_html=True)

            # Mini Execution Trace Card
            st.markdown(
                f"""
                <div class="trace-card">
                    <div class="trace-title">// EXECUTION_TRACE</div>
                    <div class="trace-body">
                        > EVALUATED: {result['total_combinations_evaluated']} combinations
                         |  CLASHES: 0
                         |  DOUBLE-CAT: {variant['double_cat_count']}
                         |  CREDITS: {variant['total_credits']}
                         |  LATENCY: {result['latency_ms']}ms
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Score Breakdown Panel
            st.markdown('<div class="code-header">// SCORE_BREAKDOWN</div>', unsafe_allow_html=True)
            bd = variant["score_breakdown"]
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("Total Score", f"{variant['total_score']} / 100")
            c2.metric("Faculty Tiers", f"{bd.get('faculty', 0)} / 100")
            c3.metric("Schedule Comfort", f"{bd.get('comfort', 0)} / 100")
            c4.metric("Commute Priority", f"{bd.get('commute', 0)} / 100")

            # Selected Courses Summary
            with st.expander("View Selected Course Sections", expanded=False):
                for o in variant["selected_offerings"]:
                    st.markdown(
                        f"- **`{o['course_code']}`** — {o['course_title']} | "
                        f"**{o['faculty']}** (`T{o['faculty_tier']}`) | "
                        f"Slots: `{'+'.join(o['slots'])}` | Venue: `{o['venue']}` | {o['credits']} cr"
                    )


if __name__ == "__main__":
    main()