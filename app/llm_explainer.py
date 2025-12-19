def generate_explanation(roadmap_plan, github_activity, inferred_role):
    return (
        f"This roadmap is designed for a {inferred_role}. "
        f"Given your GitHub activity level is {github_activity}, "
        f"the plan prioritizes strengthening weak areas first, "
        f"followed by applied project work."
    )
