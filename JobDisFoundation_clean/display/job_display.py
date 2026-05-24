"""
display/job_display.py
Pretty-print job listings and save results to JSON.
"""

import json


class JobDisplay:
    """Console display and file export for job listings."""

    @staticmethod
    def print_job(job, index=None):
        prefix = f"[{index}] " if index is not None else ""
        print(f"\n{'='*60}")
        print(f"{prefix}📌 {job.title}")
        print(f"   🏢 Company  : {job.company}")
        print(f"   📍 Location : {job.location}")
        print(f"   💼 Type     : {job.job_type}")
        print(f"   📅 Posted   : {job.date_posted}")
        print(f"   📝 Summary  : {job.description[:120]}...")
        print(f"   🔗 Apply    : {job.url}")
        print(f"{'='*60}")

    @staticmethod
    def print_jobs(jobs):
        if not jobs:
            print("\n⚠️  No jobs found matching your criteria.\n")
            return
        print(f"\n✅ Found {len(jobs)} job(s):")
        for i, job in enumerate(jobs, start=1):
            JobDisplay.print_job(job, index=i)

    @staticmethod
    def save_to_json(jobs, filename="jobs_output.json"):
        with open(filename, "w") as f:
            json.dump([j.to_dict() for j in jobs], f, indent=2)
        print(f"\n💾 Saved {len(jobs)} job(s) to '{filename}'")
