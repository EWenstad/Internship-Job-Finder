# Internship and Job Finder
This is a python tool that collects various job/internship postings from multiple companies across multiple job listing platforms (Greenhouse and lever), stores them in a local database, and displays them in a simple web interface with a search and filter.

# Why did I build this?
As a EECS (Electrical Engineering and Computer Sciences) major who is searching for summer internships, I got tired of manually searching companies career pages. So, I built this to solve that problem while also learning real Full-Stack software engineering skills (reading API's, handling messy data, working with a database, and building a simple web application from scratch).

# Features
- Fetches live job postings from multiple comanies across two different job listing platforms (Lever and Greenhouse)
- Normalizes the inconsistant data from both platforms into a common format
- Filters listings by keywords, location, and commitment status (Title check if it is an internship or not)
- Stores the filtered listings into a local SQLite database with an automatic duplicate detector
- Detects and reports new listings since the last run
- Has a configuration file ('config.json') that lets you add different companies or change the search criteria without touching the logic code
- Simple Flask web page to view results, that also has a live search feature and sorting

# Tech Stack
- Python
- Flask
- SQLite
- requests (API calls)
- HTML/CSS

# How to run this program
1. Clone this repo
2. Install: pip3 install flask requests
3. Edit 'config.json' to add any company of your choice (specify their platform, Lever or Greenhouse, and add their url), as well as keywords or locations you want to filter by
4. Fetch and store the results: python3 Fetch.py
5. Start up the web application: python3 app.py
6. Visit 'http://127.0.0.1:5000' in your browser

# What I learned
- How to reverse-engineer a webiste's underlying API by inspecting network requests in browser developer tools
- Handling real-world data inconsistencies (Missing fields, mislabeled categories, and different formats across different platforms)
- Designing a normalization section so the rest of my program/application does not need to know where the data came from
- SQL Basics: Creating a table, inserting data, and preventing duplicates
- Building a basic Flask web application: routes, HTML/CSS, and Search bar

# Future Additions
- Adding more platforms than just Lever and Greenhouse
- Editing companies and search criteria in the web application
- Deploying it so it can be used outside of my local device
- Predictions on possible posting windows based on historical data
