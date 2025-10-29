from flask import Flask, request, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route('/')
def home():
    return "✅ Virology Job Scraper API is running."

@app.route('/jobs')
def get_jobs():
    keyword = request.args.get('keyword', 'virology')
    jobs = []

    # 🧬 Nature Careers
    try:
        url = f"https://www.nature.com/naturecareers/searchjobs/?Keywords={keyword}"
        res = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=10)
        soup = BeautifulSoup(res.text, 'html.parser')

        for item in soup.select('.lister__item')[:10]:
            title_tag = item.select_one('.lister__header a')
            title = title_tag.text.strip() if title_tag else ''
            link = title_tag['href'] if title_tag else ''
            if link and not link.startswith('http'):
                link = 'https://www.nature.com' + link

            meta = item.select('.lister__meta .lister__meta-item')
            company = meta[0].text.strip() if len(meta) > 0 else ''
            location = meta[1].text.strip() if len(meta) > 1 else ''
            date_posted = item.select_one('.lister__meta .lister__meta-item--posted')
            date = date_posted.text.strip() if date_posted else 'N/A'

            summary_tag = item.select_one('.lister__body')
            summary = summary_tag.text.strip() if summary_tag else 'No summary available.'

            jobs.append({
                "source": "Nature Careers",
                "title": title,
                "company": company,
                "location": location,
                "date_posted": date,
                "summary": summary,
                "url": link
            })
    except Exception as e:
        print("Nature scrape error:", e)

    # 🧬 ScienceJobs.org
    try:
        sci_url = f"https://sciencejobs.org/job/search/index?keyword={keyword}"
        res2 = requests.get(sci_url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=10)
        soup2 = BeautifulSoup(res2.text, 'html.parser')

        for item in soup2.select('.job-info')[:10]:
            title_tag = item.select_one('.job-title a')
            title = title_tag.text.strip() if title_tag else ''
            link = title_tag['href'] if title_tag else ''
            if link and not link.startswith('http'):
                link = 'https://sciencejobs.org' + link

            company = item.select_one('.job-company')
            location = item.select_one('.job-location')
            date_tag = item.select_one('.job-date')
            summary_tag = item.select_one('.job-desc p')

            jobs.append({
                "source": "ScienceJobs.org",
                "title": title,
                "company": company.text.strip() if company else '',
                "location": location.text.strip() if location else '',
                "date_posted": date_tag.text.strip() if date_tag else 'N/A',
                "summary": summary_tag.text.strip() if summary_tag else 'No summary available.',
                "url": link
            })
    except Exception as e:
        print("ScienceJobs scrape error:", e)

    return jsonify({"keyword": keyword, "results": jobs})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)

