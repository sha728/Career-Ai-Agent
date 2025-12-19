import json
from pathlib import Path
from modules.resume_parser import parse_resume
from modules.github_analyzer import safe_analyze_github
from app.recommender import generate_roadmap

ROOT_DIR = Path(__file__).resolve().parent.parent
MEMORY_FILE = ROOT_DIR / "memory" / "memory.json"


# -------------------------
# MEMORY HANDLING
# -------------------------
def load_memory():
    if not MEMORY_FILE.exists() or MEMORY_FILE.stat().st_size == 0:
        return {}
    return json.loads(MEMORY_FILE.read_text())


def save_memory(memory):
    MEMORY_FILE.parent.mkdir(exist_ok=True)
    MEMORY_FILE.write_text(json.dumps(memory, indent=2))


# -------------------------
# MAIN AGENT
# -------------------------
def run_agent(resume_path: str):

    memory = load_memory()

    # 1️⃣ Parse resume
    resume_data = parse_resume(resume_path)

    normalized_skills = resume_data["normalized_skills"]
    skill_confidence = resume_data["skill_confidence"]
    education = resume_data["education"]
    github_username = resume_data.get("github_username")

    # 2️⃣ GitHub analysis (SAFE)
    github_data = safe_analyze_github(github_username)
    github_activity = github_data["activity"]["activity_level"]
    github_skills = set(github_data.get("inferred_skills", []))

    # 3️⃣ Boost confidence using GitHub
    for skill in skill_confidence:
        if skill in github_skills:
            skill_confidence[skill] = "High"

    # 4️⃣ Generate roadmap
    roadmap_plan = generate_roadmap(
        skills=normalized_skills,
        skill_confidence=skill_confidence,
        github_activity=github_activity,
        education=education
    )

    result = {
        "github_username": github_username,
        "skills": normalized_skills,
        "skill_confidence": skill_confidence,
        "github_analysis": github_data,
        "education": education,
        "roadmap_plan": roadmap_plan
    }

    # Save ONLY resume + roadmap, NOT GitHub failures
    memory["last_run"] = {
        "skills": normalized_skills,
        "skill_confidence": skill_confidence,
        "education": education,
        "roadmap_plan": roadmap_plan
    }
    save_memory(memory)


    return result



# -------------------------
# DEBUG ENTRY
# -------------------------
if __name__ == "__main__":
    print(run_agent("data/resumes/sample_resume.pdf"))
