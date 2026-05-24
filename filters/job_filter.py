"""
filters/job_filter.py
Filter and sort job listings.
"""


class JobFilter:
    """Static helper methods to filter and sort Job lists."""

    @staticmethod
    def by_job_type(jobs, job_type):
        """e.g. job_type='Full-Time' | 'Part-Time' | 'Remote' | 'Internship' | 'Contract'"""
        return [j for j in jobs if job_type.lower() in j.job_type.lower()]

    @staticmethod
    def by_location(jobs, location):
        """Filter by location keyword (city, country, 'Remote', etc.)"""
        return [j for j in jobs if location.lower() in j.location.lower()]

    @staticmethod
    def by_keyword(jobs, keyword):
        """Filter jobs where keyword appears in title or description."""
        kw = keyword.lower()
        return [j for j in jobs if kw in j.title.lower() or kw in j.description.lower()]

    @staticmethod
    def sort_by_date(jobs, newest_first=True):
        """Sort jobs by date_posted."""
        return sorted(jobs, key=lambda j: j.date_posted, reverse=newest_first)

    @staticmethod
    def apply_all(jobs, job_type=None, location=None, keyword=None):
        """Apply all active filters in one call."""
        if job_type:
            jobs = JobFilter.by_job_type(jobs, job_type)
        if location:
            jobs = JobFilter.by_location(jobs, location)
        if keyword:
            jobs = JobFilter.by_keyword(jobs, keyword)
        return JobFilter.sort_by_date(jobs)
