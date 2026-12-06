# UI Design Specification — VIT FFCS Master Timetable Studio

## 1. Design Philosophy: "Matte Silicon & PCB" Engineering Studio
Built around a **100% deterministic, rule-based engine** (zero AI guesswork), the interface uses a refined **matte hardware aesthetic** inspired by printed circuit boards (PCBs) and IC microchips. It replaces harsh neon glare with understated, high-contrast engineering tones—giving B.Tech students a tactile, futuristic academic workspace that stays effortless to scan under FFCS registration pressure.

### Core UX Principles
1. **1:1 Backend Alignment:** Every UI control maps directly to `INTENT.md` and `RULES_ENGINE.md`—no gimmick toggles or arbitrary ratings.
2. **Hardware Clarity:** Theory blocks, Lab blocks, Tier selectors, and Constraints are visually distinct through muted material tones and chamfered microchip silhouettes rather than loud colors.
3. **Explainable Output:** Students see exact deterministic scoring breakdowns and a live execution trace for every generated timetable variant.

---

## 2. Visual System

### Color Palette (Matte Hardware Dark Mode)
| Role | Hex | Usage |
| :--- | :--- | :--- |
| **Matte Charcoal Canvas** | `#12161D` | Primary PCB background surface |
| **Silicon Panel Surface** | `#1A2029` | Sidebar, timetable grid container, cards |
| **Muted Steel-Blue (Theory)** | `#3B5B6D` | Theory slot microchips (`[A1+TA1]`) |
| **Slate-Violet (Lab)** | `#4B4666` | Lab & embedded slot microchips (`[L31+L32]`) |
| **Brushed Copper (Accent)** | `#C28B62` | Active toggles, PCB trace lines, pin activation, primary CTA |
| **Sage Signal (Valid)** | `#6FA888` | `ENGINE: DETERMINISTIC` pill, `0 CLASHES DETECTED` |
| **Muted Rust (Violation)** | `#C95B5B` | Slot clashes, Double-CAT flags, credit limit alerts |
| **Etched Slate Text** | `#E5E9F0` / `#8A94A6` | Primary laser-etched labels / secondary metadata |

### Background & Surface Texture
* **PCB Canvas:** Matte `#12161D` surface layered with a low-opacity micro-via dot matrix and fine copper circuit traces (`rgba(194, 139, 98, 0.12)`).
* **Typography:** `Inter` / `Space Grotesk` for UI structure; `JetBrains Mono` for code-syntax headers, slot tags, course codes, and execution traces.

---

## 3. Microchip Components & Subtle Circuit Gestures
All interactive polish is implemented in lightweight CSS (`styles.py`) with zero external animation libraries:
* **IC Microchip Cards:** Course blocks and `T1 / T2 / T3` tier selectors feature dark matte silicon fills, crisp chamfered corners, subtle metallic contact pins along the top/bottom edges, and laser-etched monospace labels.
* **Pin Activation (Hover):** Hovering a microchip card gently brightens its contact pins from matte bronze to warm brushed copper (`#C28B62`) and lifts the chip `2px` (`0.2s ease`).
* **Muted Copper Trace Pulse:** A subtle, single-pass metallic border sheen glides across the hovered chip—evoking a live signal on a PCB with zero neon bloom.
* **Tactile Detent (Click):** Tier chips and the **GENERATE TIMETABLES** button subtly compress (`scale(0.98)`) on press for a crisp mechanical feel.

---

## 4. Input Architecture (Left Sidebar — Code-Syntax Sections)
Structured into four sequential, monospace-labeled blocks matching the FastAPI `GenerateRequest` schema:

### `// 01_SUBJECT_PRIORITY`
* Add or select course offerings (`course_code`, `course_title`, `credits`, `course_type`, `slots`, `faculty`, `venue`).
* Order subjects from highest to lowest priority so core courses take precedence during combination generation.

### `// 02_FACULTY_TIERS`
* Hardware-style segmented microchip pills (**`T1`** Preferred, **`T2`** Acceptable, **`T3`** Fallback) assigned per faculty offering.

### `// 03_HARD_CONSTRAINTS` (Stage 1 Pass/Fail Filters)
* **Zero Slot Clashes:** Locked `ON` by default (theory + lab clash matrix).
* **Prevent Double-CAT:** Toggle `ON/OFF` to eliminate combinations with two CAT exams on the same day.
* **Avoid 8:00 AM:** Toggle `ON/OFF` to filter out early morning slots.
* **5:00 PM Cutoff:** Toggle `ON/OFF` to filter out late evening slots.
* **Credit Bounds:** Min/Max credit range (default `16–27` credits).

### `// 04_OPTIMIZATION_RANK` (Stage 2 Weighted Scoring)
* Ordered priority list ranking the 3 deterministic scoring dimensions (`1st` → `2nd` → `3rd`):
  1. `01_FACULTY` (Maximizes Tier 1 faculty allocation)
  2. `02_COMFORT` (Optimizes lunch windows and minimizes awkward gaps)
  3. `03_COMMUTE` (Minimizes back-to-back campus building transitions, e.g., PRP ↔ SJT ↔ TT)
* **Primary CTA:** Brushed-copper framed **`GENERATE TIMETABLES`** hardware button.

---

## 5. Output Canvas (Stage 3 Multi-Variant Results)
* **Top Status Bar:** Displays the sage **`● ENGINE: DETERMINISTIC`** badge and **`0 CLASHES DETECTED`** indicator.
* **Variant Tabs:** Clean tabs for **`Option #1 (Score)`**, **`Option #2`**, and **`Option #3`**.
* **Weekly Timetable Grid (Mon–Fri):** Color-coded IC microchip blocks (Steel-Blue for Theory, Slate-Violet for Lab) with hover pin-activation.
* **Mini Execution Trace Card:** Terminal-style brushed-copper readout box showing live engine telemetry:
  ```text
  > EVALUATED: 142 combinations | CLASHES: 0 | DOUBLE-CAT: 0 | LATENCY: 14ms