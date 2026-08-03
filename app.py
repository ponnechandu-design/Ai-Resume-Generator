import argparse
import json
from pathlib import Path

from resume_generator import generate_resume


def main():
    parser = argparse.ArgumentParser(description="Generate a polished resume from profile data")
    parser.add_argument("profile", nargs="?", help="Path to a JSON file containing the profile")
    args = parser.parse_args()

    if args.profile:
        profile_path = Path(args.profile)
        if not profile_path.exists():
            raise FileNotFoundError(f"Profile file not found: {profile_path}")
        profile = json.loads(profile_path.read_text(encoding="utf-8"))
    else:
        profile = {
            "full_name": "Your Name",
            "job_title": "Professional",
            "email": "you@example.com",
            "phone": "555-0000",
            "location": "City, State",
            "summary": "A results-focused professional with a track record of delivering impact.",
            "skills": ["Communication", "Problem Solving", "Leadership"],
            "experience": [],
            "education": [],
        }

    print(generate_resume(profile))


if __name__ == "__main__":
    main()
