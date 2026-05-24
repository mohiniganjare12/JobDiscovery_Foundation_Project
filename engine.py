"""
engine.py
JobDiscoveryEngine — ties fetching, filtering, and display together.
"""

from fetcher.job_fetcher import JobFetcher
from filters.job_filter  import JobFilter
from display.job_display import JobDisplay


class JobDiscoveryEngine:
    """
    Main orchestrator for the Job Discovery Foundation.

    Args:
        use_mock (bool): Use mock data (True) or live API (False).
        api_key  (str) : RapidAPI key — required only when use_mock=False.
    """

    def __init__(self, use_mock=True, api_key=None):
        self.fetcher = JobFetcher(use_mock=use_mock, api_key=api_key)
        self.display = JobDisplay()

    def discover(
        self,
        query          = "python developer",
        location       = "India",
        filter_type    = None,
        filter_location= None,
        filter_keyword = None,
        save_results   = False,
        output_file    = "jobs_output.json",
    ):
        """
        Full pipeline: fetch → filter → display → (optionally) save.

        Returns:
            list[Job]: The filtered job listings.
        """
        print(f"\n🔍 Searching: '{query}'  |  Location: '{location}'")

        jobs = self.fetcher.fetch(query=query, location=location)
        jobs = JobFilter.apply_all(
            jobs,
            job_type = filter_type,
            location = filter_location,
            keyword  = filter_keyword,
        )

        self.display.print_jobs(jobs)

        if save_results:
            self.display.save_to_json(jobs, filename=output_file)

        return jobs
