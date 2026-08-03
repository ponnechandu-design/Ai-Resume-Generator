# AI Resume Generator

This project turns a structured profile into a polished resume draft and serves it as a modern web app.

## Run the web app

```bash
python -m pip install -r requirements.txt
python server.py
```

Then open http://localhost:5000 in your browser.

## Run the generator from the command line

```bash
python app.py sample_profile.json
```

## Run tests

```bash
python -m pytest -q
```

## Example profile structure

```json
{
  "full_name": "Sarah Chen",
  "job_title": "Data Analyst",
  "email": "sarah.chen@example.com",
  "phone": "555-0100",
  "location": "Seattle, WA",
  "summary": "I turn messy data into clear business insights.",
  "skills": ["Python", "SQL", "Power BI"],
  "experience": [
    {
      "company": "Northwind Labs",
      "role": "Analyst",
      "years": "2022-Present",
      "details": "Built dashboards and automated reporting."
    }
  ],
  "education": ["B.S. in Statistics, University of Washington"]
}
```
