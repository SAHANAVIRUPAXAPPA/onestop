print("APP STARTED")

from ats_analyzer import analyze_resume
from tracker import add_application, update_status, list_applications

def ats_flow():
    resume = input("\nPaste Resume Text:\n")
    jd = input("\nPaste Job Description:\n")

    result = analyze_resume(resume, jd)

    print("\n--- ATS RESULT ---")
    print(f"ATS Match Score: {result['ats_score']}%")

    print("\nMissing Keywords:")
    for k in result["missing_keywords"]:
        print("-", k)

def tracker_flow():
    while True:
        print("\n=== JOB APPLICATION TRACKER ===")
        print("1. Add new application")
        print("2. Update application status")
        print("3. View all applications")
        print("4. Back")

        choice = input("Choose: ")

        if choice == "1":
            company = input("Company name: ")
            role = input("Role applied for: ")
            add_application(company, role)
            print("✔ Application added")

        elif choice == "2":
            company = input("Company name: ")
            status = input("Status (Applied / Interview / Rejected / Accepted): ")
            update_status(company, status)
            print("✔ Status updated")

        elif choice == "3":
            apps = list_applications()
            print("\n--- APPLICATIONS ---")
            for a in apps:
                print(f"{a['company']} | {a['role']} | {a['status']} | {a['applied_on']}")

        elif choice == "4":
            break

def main():
    while True:
        print("\n=== OneStop – ATS + Job Tracker ===")
        print("1. Analyze Resume vs JD (ATS)")
        print("2. Job Application Tracker")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            ats_flow()
        elif choice == "2":
            tracker_flow()
        elif choice == "3":
            break

if __name__ == "__main__":
    main()
