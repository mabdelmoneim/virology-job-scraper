# Virology Job Scraper

A small Flask API that searches two science job boards, Nature Careers and ScienceJobs.org, and returns the results as JSON.

## Run it

```bash
pip install -r requirements.txt
gunicorn main:app
```

## Use it

```
GET /jobs?keyword=virology
```

It returns up to 10 jobs from each site:

```json
{
  "keyword": "virology",
  "results": [
    {
      "source": "Nature Careers",
      "title": "...",
      "company": "...",
      "location": "...",
      "date_posted": "...",
      "summary": "...",
      "url": "..."
    }
  ]
}
```

If one site is down or changes its layout, the API still returns the jobs from the other.

`render.yaml` contains the settings to deploy it on Render.

Built with Python, Flask, Requests and BeautifulSoup.
