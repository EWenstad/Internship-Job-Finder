# 1. Fetches URL of Website #
# 2. Prases JSON #
# 3. Loop Postings #
# 4. Prints Desired Listings #

import requests

response = requests.get('https://api.lever.co/v0/postings/palantir')
data = response.json()
keywords = []
locations = []
commitment = ['internship']

print("Status Code:", response.status_code) # Outputs 200 if working website #

for position in data:
    keyword_ok = not keywords or any(word in position['text'].lower() for word in keywords) # Checks if a list of keywords exists and if the desired title is in that list #
    location_ok = not locations or any(word in position['categories']['location'].lower() for word in locations) # Checks if a list of locations exists and if the desired location is in that list #
    commitment_ok = not commitment or any(word in position['categories']['commitment'].lower() for word in commitment)

    if commitment_ok:
        """if not locations and not keywords:
            print(title)
            print(position['hostedUrl'])

        elif any(word in loc.lower() for word in locations) and not keywords:
            print(title)
            print(position['hostedUrl'])
            
        elif not locations and any(word in title.lower() for word in keywords):
            print(title)
            print(position['hostedUrl'])

        elif any(word in loc.lower() for word in locations) and any(word in title.lower() for word in keywords):
            print(title)
            print(position['hostedUrl']) """
        
        if location_ok and keyword_ok:
            print(position['text'])
            print(position['categories']['location'])
            print(position['hostedUrl'])

    