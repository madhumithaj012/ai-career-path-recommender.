def get_user_input():
    print("✨ Welcome to AI Career Path Recommender ✨\n")

    # --- Skills ---
    skills = input("Enter your skills (comma separated): ").split(",")
    education = input("Enter your highest education (e.g., B.Tech CSE, MBA, Diploma): ")

    # --- Personality & Preferences ---
    prefers_indoor = input("Do you prefer indoor jobs? (yes/no): ").lower()
    prefers_team = input("Do you prefer working in teams? (yes/no): ").lower()
    prefers_creative = input("Do you enjoy creative tasks? (yes/no): ").lower()
    prefers_analytics = input("Do you enjoy working with data and analysis? (yes/no): ").lower()
    prefers_leadership = input("Do you like leadership/management roles? (yes/no): ").lower()

    # --- Work Environment ---
    workspace = input("Preferred workspace? (remote/onsite/hybrid): ").lower()
    industry = input("Which industry do you prefer? (IT/Finance/Healthcare/Research/Startup/Other): ")

    # --- Career Goals ---
    salary_focus = input("Do you prioritize high salary? (yes/no): ").lower()
    stability_focus = input("Do you prefer stable government/long-term jobs? (yes/no): ").lower()
    growth_focus = input("Do you prefer high-growth fast-paced jobs? (yes/no): ").lower()

    return {
        "skills": [s.strip() for s in skills if s.strip()],
        "education": education,
        "prefers_indoor": prefers_indoor,
        "prefers_team": prefers_team,
        "prefers_creative": prefers_creative,
        "prefers_analytics": prefers_analytics,
        "prefers_leadership": prefers_leadership,
        "workspace": workspace,
        "industry": industry,
        "salary_focus": salary_focus,
        "stability_focus": stability_focus,
        "growth_focus": growth_focus
    }
