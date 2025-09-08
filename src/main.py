from questionnaire import get_user_input
from data_loader import load_jobs
def main():
    user_profile = get_user_input()
    print("\n✅ User Profile Collected:")
    print(user_profile)

    jobs = load_jobs()
    print("\n📂 Jobs Loaded (first 5 rows):")
    print(jobs.head())

if __name__ == "__main__":
    main()