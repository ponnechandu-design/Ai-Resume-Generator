def generate_resume(profile):
    """Create a polished text-based resume from a profile dictionary."""
    full_name = profile.get("full_name", "Your Name")
    job_title = profile.get("job_title", "Professional")
    email = profile.get("email", "")
    phone = profile.get("phone", "")
    location = profile.get("location", "")
    summary = profile.get("summary", "")
    skills = profile.get("skills", [])
    experience = profile.get("experience", [])
    education = profile.get("education", [])

    lines = []
    lines.append(full_name)
    lines.append(job_title)
    lines.append("")

    lines.append("Contact Information")
    lines.append("-" * 20)
    contact_info = [item for item in [email, phone, location] if item]
    if contact_info:
        lines.append(" | ".join(contact_info))
    else:
        lines.append("Add contact details")
    lines.append("")

    lines.append("Professional Summary")
    lines.append("-" * 20)
    lines.append(summary or "A results-focused professional with strong experience.")
    lines.append("")

    lines.append("Skills")
    lines.append("-" * 20)
    lines.append(", ".join(skills) if skills else "Add your top skills")
    lines.append("")

    if experience:
        lines.append("Experience")
        lines.append("-" * 20)
        for item in experience:
            company = item.get("company", "")
            role = item.get("role", "")
            years = item.get("years", "")
            details = item.get("details", "")
            header = f"{role} at {company}" if company and role else company or role
            if header:
                lines.append(header)
            if years:
                lines.append(f"Dates: {years}")
            if details:
                lines.append(details)
            lines.append("")

    if education:
        lines.append("Education")
        lines.append("-" * 20)
        for item in education:
            if isinstance(item, dict):
                school = item.get("school", "")
                degree = item.get("degree", "")
                years = item.get("years", "")
                entry = f"{degree} | {school}" if degree and school else school or degree
                if years:
                    entry = f"{entry} ({years})"
                lines.append(entry)
            else:
                lines.append(item)
        lines.append("")

    return "\n".join(lines).strip()
