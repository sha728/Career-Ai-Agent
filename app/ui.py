import sys
import json
import tempfile
from pathlib import Path

import streamlit as st

# -----------------------------------------------------
# PATH FIX (IMPORTANT)
# -----------------------------------------------------
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT_DIR))

from app.agent import run_agent

MEMORY_FILE = ROOT_DIR / "memory" / "memory.json"
MEMORY_FILE.parent.mkdir(exist_ok=True)

# -----------------------------------------------------
# STREAMLIT CONFIG
# -----------------------------------------------------
st.set_page_config(
    page_title="Career AI Agent",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -----------------------------------------------------
# SESSION STATE INIT
# -----------------------------------------------------
st.session_state.setdefault("analysis_result", None)
st.session_state.setdefault("ai_explanation", None)
st.session_state.setdefault("last_resume_hash", None)

# -----------------------------------------------------


# -----------------------------------------------------
# GLOBAL STYLES
# -----------------------------------------------------
st.markdown("""
<style>
body { background: radial-gradient(circle at top, #0f172a, #020617); }
.block-container { padding-top: 2rem; }
.metric-box {
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    border-radius: 16px;
    padding: 20px;
    color: white;
    text-align: center;
}
.skill-chip {
    display:inline-block; padding:8px 14px; margin:6px;
    border-radius:999px; background:rgba(59,130,246,0.15);
    border:1px solid rgba(59,130,246,0.4); color:#93c5fd;
}
.roadmap-card {
    background:rgba(255,255,255,0.05);
    border-radius:18px; padding:22px;
    margin-bottom:16px; border-left:4px solid #38bdf8;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------
# HEADER
# -----------------------------------------------------
st.markdown("""
<h1>🧠 Career AI Agent</h1>
<p style="color:#94a3b8;">
AI-powered career roadmap using resume + GitHub intelligence.
</p>
""", unsafe_allow_html=True)

# -----------------------------------------------------
# UPLOAD SECTION
# -----------------------------------------------------
st.markdown("## 📄 Upload Resume")

uploaded_file = st.file_uploader(
    "Upload your resume (PDF)",
    type=["pdf"],
    help="PDF only. File name does NOT matter."
)

resume_path = None

if uploaded_file:
    # ✅ READ ONCE ONLY
    resume_bytes = uploaded_file.getvalue()
    resume_hash = hash(resume_bytes)

    # 🔄 Reset EVERYTHING on new resume
    if resume_hash != st.session_state.last_resume_hash:
        st.session_state.last_resume_hash = resume_hash
        st.session_state.analysis_result = None
        st.session_state.ai_explanation = None

        if MEMORY_FILE.exists():
            MEMORY_FILE.unlink()  # 🔥 full reset

    # Save resume to temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(resume_bytes)
        resume_path = tmp.name


# -----------------------------------------------------
# RUN ANALYSIS
# -----------------------------------------------------
if uploaded_file and st.button("🚀 Begin Analysis"):
    with st.spinner("🔍 Analyzing resume & GitHub signals..."):
        result = run_agent(resume_path)

    st.session_state.analysis_result = result
    MEMORY_FILE.write_text(json.dumps(result, indent=2))



# -----------------------------------------------------
# SHOW RESULTS
# -----------------------------------------------------
# =====================================================
# SHOW RESULTS (ONLY AFTER UPLOAD)
# =====================================================
result = st.session_state.analysis_result

if not uploaded_file:
    st.stop()   # 🚫 stops UI from rendering cached results

if result:
    st.markdown("## 📊 Candidate Overview")


    c1, c2, c3 = st.columns(3)

    c1.markdown(
        f"<div class='metric-box'>🎯 Target Role<br><b>{result['roadmap_plan']['inferred_role']}</b></div>",
        unsafe_allow_html=True
    )
    c2.markdown(
        f"<div class='metric-box'>📉 GitHub Activity<br><b>{result['github_analysis'].get('activity', {}).get('activity_level', 'Unknown')}</b></div>",
        unsafe_allow_html=True
    )
    c3.markdown(
        f"<div class='metric-box'>📦 Repos<br><b>{result['github_analysis'].get('repo_count', 0)}</b></div>",
        unsafe_allow_html=True
    )
    activity = result["github_analysis"].get("activity", {})
    reason = result["github_analysis"].get("reason")

    if not result["github_analysis"]["github_found"]:
        st.warning(f"GitHub issue: {reason}")


    # ---------------- SKILLS ----------------
    st.markdown("## 🛠 Skills")
    for skill, level in result["skill_confidence"].items():
        st.markdown(
            f"<span class='skill-chip'>{skill} — {level}</span>",
            unsafe_allow_html=True
        )

    # ---------------- ROADMAP ----------------
    st.markdown("## 🧭 Learning Roadmap")
    for step in result["roadmap_plan"]["roadmap"]:
        st.markdown(f"""
        <div class="roadmap-card">
            <h4>{step['skill']}</h4>
            <p>{step['recommended_action']}</p>
            <p style="color:#94a3b8;">
                ⏱ {step['estimated_weeks']} weeks · 🎯 {step['priority_score']}
            </p>
        </div>
        """, unsafe_allow_html=True)

    # ---------------- AI EXPLANATION ----------------
    st.markdown("## 🤖 AI Career Mentor")

    if st.button("✨ Ask AI to Explain My Roadmap"):
        with st.spinner("🧠 AI is reasoning..."):
            try:
                from app.llm_explainer import generate_explanation
                st.session_state.ai_explanation = generate_explanation(
                    roadmap_plan=result["roadmap_plan"],
                    github_activity=result["github_analysis"]["activity"]["activity_level"],
                    inferred_role=result["roadmap_plan"]["inferred_role"]
                )
            except Exception as e:
                st.session_state.ai_explanation = f"AI unavailable: {e}"

    if st.session_state.ai_explanation:
        st.markdown("### 📘 Personalized Explanation")
        st.write(st.session_state.ai_explanation)
