# VIT FFCS Master Timetable Studio — Frontend

- **Applicant Name:** Rangoli Raj Srivastava
- **Chosen Task:** Task 2 — Build a useful VIT-centric project
- **Backend Repository:** `repo url`

## Preview
![VIT FFCS Master Studio](assets/ui-preview.png)

## Project Summary
A Matte Silicon & PCB-themed Streamlit frontend for the VIT FFCS Master Timetable Engine. It provides a hardware-inspired studio interface with IC microchip course blocks, brushed-copper hover interactions, faculty tier selectors (`T1/T2/T3`), hard-constraint toggles, and a live execution trace connected to the FastAPI backend.

## Technology Stack
- **Framework:** Streamlit
- **HTTP Client:** Requests
- **Styling:** Custom CSS (`styles.py`) + Dark Theme Config (`.streamlit/config.toml`)
- **Design Spec:** `UIDESIGN.md`

## Setup & Run Commands
Make sure the FastAPI backend is running at `http://127.0.0.1:8000` first, then run:

```bash
git clone [https://github.com/USERNAME/vit-ffcs-ui.git](https://github.com/YOUR_USERNAME/vit-ffcs-ui.git)
cd vit-ffcs-ui
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m streamlit run app.py