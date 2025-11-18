import requests

url = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+top+10+pl_name+from+ps&format=json"

response = requests.get(url)
data = response.json()

for planet in data:
    print(planet['pl_name'])