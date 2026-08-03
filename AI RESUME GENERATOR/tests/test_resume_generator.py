from resume_generator import generate_resume


def test_generate_resume_includes_core_sections_and_contact_details():
    profile = {
        "full_name": "Sarah Chen",
        "job_title": "Data Analyst",
        "email": "sarah.chen@example.com",
        "phone": "555-0100",
        "location": "Seattle, WA",
        "summary": "I turn messy data into clear business insights.",
        "skills": ["Python", "SQL", "Power BI"],
        "experience": [
            {"company": "Northwind Labs", "role": "Analyst", "years": "2022-Present", "details": "Built dashboards and automated reporting."}
        ],
        "education": [{"school": "University of Washington", "degree": "B.S. in Statistics", "years": "2018-2022"}],
    }

    resume = generate_resume(profile)

    assert "Sarah Chen" in resume
    assert "Contact Information" in resume
    assert "Professional Summary" in resume
    assert "Skills" in resume
    assert "Python" in resume
    assert "sarah.chen@example.com" in resume
    assert "Northwind Labs" in resume
    assert "University of Washington" in resume
