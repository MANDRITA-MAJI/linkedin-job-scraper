from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from bs4 import BeautifulSoup
import time

app = Flask(__name__)
# This allows your HTML file to communicate with this Python script
CORS(app) 

# Without headers, LinkedIn will block the scraper
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

@app.route('/scrape', methods=['POST'])
def run_scraper():
    # 1. Get the title and location from the HTML frontend (replaces the input() command)
    data = request.json
    title = data.get('title', '').strip().title().replace(" ", "+")
    location = data.get('location', '').strip().title().replace(" ", "+")
    
    # 2. Run your exact scraping code
    start = 0
    list_url = f"https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?keywords={title}&location={location}&start={start}"
    
    response = requests.get(list_url, headers=HEADERS)
    list_soup = BeautifulSoup(response.text, "html.parser")
    page_jobs = list_soup.find_all("li")
    
    id_list = []
    for job in page_jobs:
        base_card_div = job.find("div", {"class": "base-card"})
        if base_card_div:
            job_id = base_card_div.get("data-entity-urn").split(":")[3]
            id_list.append(job_id)

    job_list = []
    
    # Let's scrape just the first 5 jobs so you aren't waiting too long while testing
    for current_job_id in id_list[:5]: 
        job_url = f"https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/{current_job_id}"
        job_response = requests.get(job_url, headers=HEADERS)
        job_soup = BeautifulSoup(job_response.text, "html.parser")
        
        job_post = {}
        
        try:
            job_post["job_title"] = job_soup.find("h2", {"class":"top-card-layout__title"}).text.strip()
        except:
            job_post["job_title"] = "Not Available"
            
        try:
            job_post["company_name"] = job_soup.find("a", {"class": "topcard__org-name-link"}).text.strip()
        except:
            job_post["company_name"] = "Not Available"
            
        try:
            job_post["time_posted"] = job_soup.find("span", {"class": "posted-time-ago__text"}).text.strip()
        except:
            job_post["time_posted"] = "Not Available"
            
        try:
            job_post["num_applicants"] = job_soup.find("span", {"class": "num-applicants__caption"}).text.strip()
        except:
            job_post["num_applicants"] = "Not Available"
            
        job_list.append(job_post)
        time.sleep(0.5) # Anti-ban pause

    # 3. Send the finished data back to the HTML frontend!
    return jsonify(job_list)

if __name__ == '__main__':
    app.run(port=5000, debug=True)