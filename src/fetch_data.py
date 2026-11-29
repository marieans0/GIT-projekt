import requests

# getting collections for collection selection
url_collections = "https://smapshot.heig-vd.ch/api/v1/collections"

response = requests.get(url_collections)

print("Statuskod:", response.status_code)

