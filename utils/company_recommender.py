import os
import requests

ADZUNA_APP_ID = os.getenv("ADZUNA_APP_ID")
ADZUNA_APP_KEY = os.getenv("ADZUNA_APP_KEY")
ADZUNA_BASE_URL = "https://api.adzuna.com/v1/api/jobs/in/search/1"


def get_companies_for_role(role: str, limit: int = 10):
    """
    Fetches real, currently-hiring companies for a given job role
    using the Adzuna Jobs API (India results).
    Returns a list of dicts: [{"company": ..., "title": ..., "location": ..., "url": ...}]
    """
    if not ADZUNA_APP_ID or not ADZUNA_APP_KEY:
        return []

    params = {
        "app_id": ADZUNA_APP_ID,
        "app_key": ADZUNA_APP_KEY,
        "results_per_page": limit,
        "what": role,
        "content-type": "application/json",
    }

    try:
        response = requests.get(ADZUNA_BASE_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException:
        return []

    companies = []
    seen = set()

    for job in data.get("results", []):
        company_name = job.get("company", {}).get("display_name")
        if not company_name or company_name in seen:
            continue
        seen.add(company_name)
        companies.append({
            "company": company_name,
            "title": job.get("title"),
            "location": job.get("location", {}).get("display_name"),
            "url": job.get("redirect_url"),
        })

    return companies