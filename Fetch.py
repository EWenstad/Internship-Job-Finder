# 1. Fetches URL of Website #
# 2. Prases JSON #
# 3. Loop Postings #
# 4. Prints Desired Listings #

import requests

job_listdict = []
lever = ['palantir', 'quantco-']
greenhouse = ['astranis']


def listings(data):
    keywords = []
    locations = []
    commitment = ['internship']
    title_check = ['intern', 'internship']
    prints = 0

    for position in data:
        keyword_ok = not keywords or any(word in position['title'].lower() for word in keywords) # Checks if a list of keywords exists and if the desired title is in that list #
        location_ok = not locations or any(word in position['location'].lower() for word in locations) # Checks if a list of locations exists and if the desired location is in that list #
        commitment_ok = not commitment or any(word in position['commitment'].lower() for word in commitment) # Checks if a list of commitments exists and if the desired commitment is in that list #
        
        intern_ok = commitment_ok or any(word in position['title'].lower() for word in title_check)

        if intern_ok:
            if location_ok and keyword_ok:
                print(position['company'])
                print(position['title'])
                print(position['location'])
                print(position['url'])
                print()
                prints += 1
        else:
            continue

    if prints == 0:
        print('No listings with the desired citeria.')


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
        dictionary['commitment'] = 'unknown'
        dictionary['url'] = job['absolute_url']
        dictionary['source'] = 'greenhouse'
        dictionary['company'] = job['company_name']
        job_listdict.append(dictionary)


for i in lever:
    normalize_lever(i)

for i in greenhouse:
    normalize_greenhouse(i)

listings(job_listdict)