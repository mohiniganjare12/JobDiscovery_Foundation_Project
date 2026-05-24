"""
data/mock_jobs.py
Sample mock job listings for testing without an API key.
"""

from models.job import Job

MOCK_JOBS = [
    Job("Python Backend Developer",   "TechCorp",         "Remote",           "Full-Time",
        "Build scalable REST APIs using FastAPI and PostgreSQL.",
        "https://example.com/job/1"),

    Job("Data Analyst",               "DataInsights",     "Bangalore, India", "Full-Time",
        "Analyze large datasets and create dashboards using Python and Tableau.",
        "https://example.com/job/2"),

    Job("Machine Learning Engineer",  "AI Labs",          "Hyderabad, India", "Full-Time",
        "Train and deploy ML models for NLP and computer vision tasks.",
        "https://example.com/job/3"),

    Job("Frontend Developer",         "WebAgency",        "Mumbai, India",    "Contract",
        "Build React-based UIs and integrate REST APIs for clients.",
        "https://example.com/job/4"),

    Job("DevOps Engineer",            "CloudBase",        "Remote",           "Full-Time",
        "Manage CI/CD pipelines, Docker containers, and Kubernetes clusters.",
        "https://example.com/job/5"),

    Job("Junior Python Developer",    "StartupXYZ",       "Pune, India",      "Part-Time",
        "Assist in building automation scripts and web scrapers using Python.",
        "https://example.com/job/6"),

    Job("AI Research Intern",         "DeepMind Solutions","Remote",          "Internship",
        "Work on cutting-edge deep learning research and publish findings.",
        "https://example.com/job/7"),

    Job("Full Stack Developer",       "FinTechPro",       "Chennai, India",   "Full-Time",
        "Django backend + React frontend for a financial analytics platform.",
        "https://example.com/job/8"),

    Job("Data Engineer",              "BigData Co",       "Bangalore, India", "Full-Time",
        "Build and maintain ETL pipelines using Apache Spark and Python.",
        "https://example.com/job/9"),

    Job("Python Automation Engineer", "AutomateIt",       "Remote",           "Full-Time",
        "Write Python scripts to automate business workflows and testing.",
        "https://example.com/job/10"),
]
