# Job Discovery Foundation 🔍

A clean, modular Python project for discovering job listings.

## 📁 Project Structure

```
JobDisFoundation/
│
├── main.py              ← ▶ RUN THIS
├── engine.py            ← Orchestrates the pipeline
├── config.py            ← Settings (mock/live, API key)
│
├── models/
│   └── job.py           ← Job data model
│
├── data/
│   └── mock_jobs.py     ← Sample job listings (demo)
│
├── fetcher/
│   └── job_fetcher.py   ← Fetch from mock or live API
│
├── filters/
│   └── job_filter.py    ← Filter by type, location, keyword
│
├── display/
│   └── job_display.py   ← Console display + JSON export
│
└── utils/
    └── helpers.py       ← Banner, section headers
```

## ▶ How to Run

```bash
cd JobDisFoundation
python main.py
```

No pip installs needed — uses only Python built-ins!

## 🌐 Switch to Live Job Data (Optional)

1. Go to https://rapidapi.com → subscribe to **JSearch** (free tier)
2. Open `config.py` and set:

```python
USE_MOCK = False
API_KEY  = "your_rapidapi_key_here"
```

## 🔧 Filter Examples

```python
engine.discover(query="python", filter_type="Full-Time")
engine.discover(query="developer", filter_location="Remote")
engine.discover(query="data", filter_keyword="spark", save_results=True)
```
