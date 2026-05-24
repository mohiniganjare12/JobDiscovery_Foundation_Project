"""
models/job.py
Defines the Job data model.
"""

from datetime import datetime


class Job:
    """Represents a single job listing."""

    def __init__(self, title, company, location, job_type, description, url, date_posted=None):
        self.title = title
        self.company = company
        self.location = location
        self.job_type = job_type
        self.description = description
        self.url = url
        self.date_posted = date_posted or datetime.now().strftime("%Y-%m-%d")

    def to_dict(self):
        return {
            "title": self.title,
            "company": self.company,
            "location": self.location,
            "job_type": self.job_type,
            "description": self.description,
            "url": self.url,
            "date_posted": self.date_posted,
        }

    def __repr__(self):
        return f"Job(title={self.title!r}, company={self.company!r}, location={self.location!r})"
