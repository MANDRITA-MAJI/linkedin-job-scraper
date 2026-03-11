# 🕵️‍♂️ LinkedIn Job Scraper

A simple, locally-run web application that allows you to search for job roles on LinkedIn and view the results in a clean, organized table.

Because web scrapers are often blocked by LinkedIn if hosted on cloud servers, this project is designed to be run locally on your own computer to mimic normal user traffic.

---

## ⚙️ Prerequisites

To run this project, you will need **Python** installed on your computer.

Download Python:  
https://www.python.org/downloads/

---

# 🚀 How to Install and Run

## 1️⃣ Step 1: Download the Code

Clone this repository to your computer using your terminal:

```bash
git clone https://github.com/MANDRITA-MAJI/linkedin-job-scraper.git
cd linkedin-job-scraper
```

Alternatively, you can download the ZIP from GitHub:  
https://github.com/MANDRITA-MAJI/linkedin-job-scraper

---

## 2️⃣ Step 2: Install the Required Libraries

This project uses several Python libraries to fetch job data and run the local server.

Run the following command in your terminal:

```bash
pip install flask flask-cors requests beautifulsoup4 pandas
```

Libraries used in this project:

- **Flask** – https://flask.palletsprojects.com/
- **Flask-CORS** – https://pypi.org/project/Flask-Cors/
- **Requests** – https://pypi.org/project/requests/
- **BeautifulSoup4** – https://www.crummy.com/software/BeautifulSoup/
- **Pandas** – https://pandas.pydata.org/

---

## 3️⃣ Step 3: Start the Backend Server

Run the Python scraper script:

```bash
python scraper.py
```

You should see a message indicating that the **server is running**.

⚠️ **Important:**  
Keep this terminal open while using the web application.

---

## 4️⃣ Step 4: Open the Web App

Open the project folder on your computer.


1. Install the **Live Server extension**:  
https://marketplace.visualstudio.com/items?itemName=ritwickdey.LiveServer

2. Right-click on:

```
index.html
```

3. Click:

```
Open with Live Server
```

---

### Option 2 (Without VS Code)

Simply double-click:

```
index.html
```

It will open in your default web browser.

---

# 🔎 Using the Scraper

1. Enter a **job title**  
   Example:

```
Python Developer
```

2. Enter a **location**  
   Example:

```
India
Remote
London
New York
```

3. Click the **Scrape** button.

4. Wait a few seconds while the scraper fetches job listings.

---