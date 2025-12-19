from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")


import os
import requests
from collections import Counter
from datetime import datetime

GITHUB_API = "https://api.github.com"
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

print("GITHUB_TOKEN loaded:", bool(GITHUB_TOKEN))


HEADERS = {}
if GITHUB_TOKEN:
    HEADERS["Authorization"] = f"token {GITHUB_TOKEN}"


# -------------------------
# FETCH REPOSITORIES
# -------------------------
def fetch_repos(username):
    url = f"{GITHUB_API}/users/{username}/repos"
    response = requests.get(url, headers=HEADERS)

    if response.status_code != 200:
        raise Exception("GitHub user not found or API limit exceeded")

    return response.json()


# -------------------------
# LANGUAGE ANALYSIS
# -------------------------
def analyze_languages(repos):
    language_counter = Counter()

    for repo in repos:
        lang = repo.get("language")
        if lang:
            language_counter[lang] += 1

    return dict(language_counter)


# -------------------------
# ACTIVITY ANALYSIS
# -------------------------
def analyze_activity(repos):
    push_dates = []

    for repo in repos:
        pushed_at = repo.get("pushed_at")
        if pushed_at:
            push_dates.append(pushed_at)

    if not push_dates:
        return {
            "activity_level": "Low",
            "last_active_days_ago": None
        }

    latest_push = max(push_dates)
    latest_date = datetime.strptime(latest_push, "%Y-%m-%dT%H:%M:%SZ")
    days_ago = (datetime.utcnow() - latest_date).days

    if days_ago <= 30:
        level = "High"
    elif days_ago <= 90:
        level = "Medium"
    else:
        level = "Low"

    return {
        "activity_level": level,
        "last_active_days_ago": days_ago
    }


# -------------------------
# SKILL INFERENCE
# -------------------------
def infer_skills_from_languages(language_stats):
    language_skill_map = {
        "Python": ["Machine Learning", "Data Analysis", "NLP"],
        "Jupyter Notebook": ["Data Science"],
        "JavaScript": ["Web Development"],
        "HTML": ["Frontend Development"],
        "CSS": ["Frontend Development"],
        "Shell": ["DevOps"],
        "Dockerfile": ["DevOps"],
        "TypeScript": ["Web Development"]
    }

    inferred = set()

    for language in language_stats:
        skills = language_skill_map.get(language, [])
        inferred.update(skills)

    return list(inferred)


# -------------------------
# MAIN ANALYSIS FUNCTION
# -------------------------
def analyze_github_profile(username):
    repos = fetch_repos(username)

    languages = analyze_languages(repos)
    activity = analyze_activity(repos)
    inferred_skills = infer_skills_from_languages(languages)

    return {
        "repo_count": len(repos),
        "languages_used": languages,
        "activity": activity,
        "inferred_skills": inferred_skills
    }


# -------------------------
# SAFE WRAPPER (AGENT-FRIENDLY)
# -------------------------
def safe_analyze_github(username):
    """
    ALWAYS returns a complete schema.
    This prevents agent/UI crashes.
    """

    default = {
        "github_found": False,
        "username": username,
        "repo_count": 0,
        "languages_used": {},
        "inferred_skills": [],
        "activity": {
            "activity_level": "Low",
            "last_active_days_ago": None
        },
        "reason": None
    }

    if not username:
        default["reason"] = "No GitHub username found in resume"
        return default

    try:
        data = analyze_github_profile(username)

        return {
            **default,
            **data,
            "github_found": True,
            "username": username
        }

    except Exception as e:
        default["reason"] = str(e)
        return default
