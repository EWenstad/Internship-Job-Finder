# 1. Fetches URL of Website #
# 2. Prases JSON #
# 3. Loop Postings #
# 4. Prints Desired Listings #
# 5. Saves Job/Internship listings in a SQL Database #

import requests
import sqlite3
import json

with open('config.json') as file:    # Opens the file so Python can read it #
    config = json.load(file)         # Takes the open file parses it to a python dictionary #

job_listdict = []
lever = config["companies"]["lever"]
greenhouse = config["companies"]["greenhouse"]
new = []


def listings(data):
    keywords = config["keywords"]
    locations = config["locations"]
    commitment = config["commitment"]
    title_check = config["title_check"]
    matches = []

    for position in data:
        keyword_ok = not keywords or any(word in position['title'].lower() for word in keywords) # Checks if a list of keywords exists and if the desired title is in that list #
        location_ok = not locations or any(word in position['location'].lower() for word in locations) # Checks if a list of locations exists and if the desired location is in that list #
        commitment_ok = not commitment or any(word in position['commitment'].lower() for word in commitment) # Checks if a list of commitments exists and if the desired commitment is in that list #
        
        intern_ok = commitment_ok or any(word in position['title'].lower() for word in title_check)

        if intern_ok:
            if location_ok and keyword_ok:
                temp = {}
                temp['company'] = position['company']
                temp['title'] = position['title']
                temp['location'] = position['location']
                temp['url'] = position['url']
                temp['commitment'] = position['commitment']
                matches.append(temp)
        else:
            continue

    """if len(matches) == 0:
        print('No listings with the desired citeria.')"""
    return matches


def normalize_lever(company):
    jobs = requests.get(f"https://api.lever.co/v0/postings/{company}").json()
    for position in jobs:
        dictionary = {}
        dictionary['title'] = position['text']
        dictionary['location'] = position['categories']['location']
        dictionary['commitment'] = position['categories'].get('commitment', '')
        dictionary['url'] = position['hostedUrl']
        dictionary['source'] = 'lever'
        dictionary['company'] = company
        job_listdict.append(dictionary)

def normalize_greenhouse(company):
    jobs = requests.get(f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs").json()
    for job in jobs['jobs']:
        dictionary = {}
        dictionary['title'] = job['title']
        dictionary['location'] = job['location']['name']
        dictionary['commitment'] = 'Unknown'
        dictionary['url'] = job['absolute_url']
        dictionary['source'] = 'greenhouse'
        dictionary['company'] = job['company_name']
        job_listdict.append(dictionary)

def save_to_db(connection, cursor, dictionary):
    try:
        cursor.execute('INSERT INTO jobs (title, location, commitment, url, source, company) VALUES (?, ?, ?, ?, ?, ?)',
                   (dictionary['title'], dictionary['location'], dictionary['commitment'], dictionary['url'], dictionary['source'], dictionary['company']))
        return True
    except sqlite3.IntegrityError:
        return False


if __name__ == '__main__':
    for i in lever:
        normalize_lever(i)

    for i in greenhouse:
        normalize_greenhouse(i)

    listings(job_listdict)

    connection = sqlite3.connect('jobs.db')
    cursor = connection.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY,
                title TEXT,
                location TEXT,
                commitment TEXT,
                url TEXT UNIQUE,
                source TEXT,
                company TEXT
        )
    ''')

    for job in job_listdict:
        if save_to_db(connection, cursor, job):
            new.append(job)
    connection.commit()
    connection.close()

    num = listings(new)
    print(f"{len(num)} new listings since last time.")



