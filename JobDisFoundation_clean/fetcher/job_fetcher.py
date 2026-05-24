"""
fetcher/job_fetcher.py
Fetches job listings from mock data or a live API (JSearch via RapidAPI).
"""

import json
import urllib.request
import urllib.parse
import urllib.error

from models.job import Job
from data.mock_jobs import MOCK_JOBS


class JobFetcher:
    """
    Fetch jobs from mock data or from the JSearch API.

    Usage:
        fetcher = JobFetcher(use_mock=True)           # demo mode
        fetcher = JobFetcher(use_mock=False, api_key="YOUR_KEY")  # live mode
    """

    def __init__(self, use_mock=True, api_key=None):
        self.use_mock = use_mock
        self.api_key = api_key

    def fetch(self, query="python developer", location="India", num_results=10):
        """Return a list of Job objects for the given query and location."""
        if self.use_mock:
            return self._fetch_mock(query)
        return self._fetch_from_api(query, location, num_results)

    # ── private helpers ──────────────────────────────────────────

    def _fetch_mock(self, query):
        query_words = query.lower().split()
        results = [
            job for job in MOCK_JOBS
            if any(w in job.title.lower() or w in job.description.lower()
                   for w in query_words)
        ]
        return results if results else list(MOCK_JOBS)

    def _fetch_from_api(self, query, location, num_results):
        if not self.api_key:
            raise ValueError("Provide an api_key to use live job data.")

        encoded = urllib.parse.quote(f"{query} in {location}")
        url = f"https://jsearch.p.rapidapi.com/search?query={encoded}&num_pages=1&page=1"

        req = urllib.request.Request(url)
        req.add_header("X-RapidAPI-Key", self.api_key)
        req.add_header("X-RapidAPI-Host", "jsearch.p.rapidapi.com")

        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = json.loads(resp.read().decode())
                return self._parse(data, num_results)
        except urllib.error.URLError as e:
            print(f"[ERROR] API request failed: {e}")
            return []

    def _parse(self, data, num_results):
        jobs = []
        for item in data.get("data", [])[:num_results]:
            city    = item.get("job_city", "")
            country = item.get("job_country", "")
            loc     = ", ".join(filter(None, [city, country]))
            jobs.append(Job(
                title       = item.get("job_title", "N/A"),
                company     = item.get("employer_name", "N/A"),
                location    = loc or "N/A",
                job_type    = item.get("job_employment_type", "N/A"),
                description = (item.get("job_description", "")[:300] + "..."),
                url         = item.get("job_apply_link", "#"),
                date_posted = item.get("job_posted_at_datetime_utc", "")[:10],
            ))
        return jobs
