# =========================================================
# ROLE-AWARE SCORING-BASED ROADMAP ENGINE (IMPROVED)
# =========================================================

# -------------------------
# ROLE → SKILL MAP (ROLE INFERENCE)
# -------------------------
ROLE_SKILL_MAP = {
    "Data Scientist": [
        "Python", "SQL", "Data Analysis", "Machine Learning",
        "Natural Language Processing", "Statistics"
    ],
    "Data Analyst": [
        "Python", "SQL", "Data Analysis",
        "Data Visualization", "Statistical Analysis"
    ],
    "Frontend Engineer": [
        "JavaScript", "HTML", "CSS", "React", "Frontend Development"
    ],
    "Backend Engineer": [
        "Python", "Java", "APIs", "Databases", "System Design"
    ],
    "DevOps Engineer": [
        "Docker", "Kubernetes", "CI/CD",
        "Cloud Computing", "DevOps"
    ]
}

DEFAULT_ROLE = "Generic Engineer"


# -------------------------
# ROLE PROFILES (WEIGHTS)
# -------------------------
ROLE_PROFILES = {
    "Data Scientist": {
        "foundational": {
            "Python": 1.2,
            "SQL": 1.1,
            "Data Analysis": 1.2
        },
        "advanced": {
            "Machine Learning": 1.3,
            "Natural Language Processing": 1.3,
            "Statistics": 1.2
        }
    },

    "Data Analyst": {
        "foundational": {
            "Python": 1.2,
            "SQL": 1.3,
            "Data Analysis": 1.3
        },
        "advanced": {
            "Data Visualization": 1.2,
            "Statistical Analysis": 1.2
        }
    },

    "Frontend Engineer": {
        "foundational": {
            "HTML": 1.3,
            "CSS": 1.2,
            "JavaScript": 1.3
        },
        "advanced": {
            "React": 1.4,
            "Frontend Development": 1.3
        }
    },

    "Backend Engineer": {
        "foundational": {
            "Python": 1.2,
            "Java": 1.2,
            "Databases": 1.2
        },
        "advanced": {
            "APIs": 1.3,
            "System Design": 1.3
        }
    },

    "DevOps Engineer": {
        "foundational": {
            "Docker": 1.3,
            "CI/CD": 1.2,
            "Cloud Computing": 1.2
        },
        "advanced": {
            "Kubernetes": 1.4,
            "DevOps": 1.3
        }
    }
}

DEFAULT_PROFILE = {
    "foundational": {},
    "advanced": {}
}


# -------------------------
# HELPER FUNCTIONS
# -------------------------
def infer_role(skills):
    """
    Infer role based on maximum skill overlap.
    """
    role_scores = {}

    for role, role_skills in ROLE_SKILL_MAP.items():
        overlap = len(set(skills) & set(role_skills))
        role_scores[role] = overlap

    if not role_scores or max(role_scores.values()) == 0:
        return DEFAULT_ROLE

    return max(role_scores, key=role_scores.get)


def confidence_score(confidence):
    return {
        "High": 80,
        "Medium": 50,
        "Low": 30
    }.get(confidence, 50)


def activity_penalty(activity_level):
    return {
        "High": 0,
        "Medium": -10,
        "Low": -25
    }.get(activity_level, -20)


def skill_weight(skill, role_profile):
    if skill in role_profile["advanced"]:
        return role_profile["advanced"][skill]
    if skill in role_profile["foundational"]:
        return role_profile["foundational"][skill]
    return 1.0


def estimate_weeks(score):
    if score >= 80:
        return 2
    elif score >= 60:
        return 3
    return 4


# -------------------------
# MAIN ROADMAP GENERATOR
# -------------------------
def generate_roadmap(skills, skill_confidence, github_activity, education):
    """
    Generate a prioritized, role-aware learning roadmap.
    `education` reserved for future weighting logic.
    """

    roadmap = []

    # 1️⃣ Infer role
    inferred_role = infer_role(skills)
    role_profile = ROLE_PROFILES.get(inferred_role, DEFAULT_PROFILE)

    # 2️⃣ Score skills
    for skill in skills:
        base = confidence_score(skill_confidence.get(skill, "Medium"))
        penalty = activity_penalty(github_activity)
        weight = skill_weight(skill, role_profile)

        # Prevent negative or invalid scores
        priority_score = max(0, int((base + penalty) * weight))

        if priority_score >= 75:
            action = "Implement real-world projects and deepen concepts"
        elif priority_score >= 55:
            action = "Practice with guided projects and exercises"
        else:
            action = "Relearn fundamentals and build basics-first projects"

        roadmap.append({
            "skill": skill,
            "priority_score": priority_score,
            "estimated_weeks": estimate_weeks(priority_score),
            "recommended_action": action,
            "reason": (
                f"{skill_confidence.get(skill)} confidence, "
                f"{github_activity} GitHub activity, "
                f"{inferred_role} role relevance"
            )
        })

    # 3️⃣ Sort by priority
    roadmap.sort(key=lambda x: x["priority_score"], reverse=True)

    focus_level = "High" if github_activity == "Low" else "Medium"

    return {
        "inferred_role": inferred_role,
        "focus_level": focus_level,
        "strategy": "Role-aware priority-driven skill reinforcement",
        "roadmap": roadmap
    }
