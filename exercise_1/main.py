import requests
from pprint import pprint

fhir_id = 1
# Define the URL for the GET request
url = f'http://137.184.71.65:8080/fhir/Patient/{fhir_id}'

# Send the GET request
response = requests.get(url)


if response.status_code == 200:
    data = response.json()

    resource_type = data.get('resourceType', 'N/A')
    name = data.get('name', [{}])[0]
    full_name = f"{name.get('given', [''])[0]} {name.get('family', '')}"
    gender = data.get('gender', 'N/A')
    address = data.get('address', [{}])[0]
    line = address.get('line', [''])[0]
    city = address.get('city', '')
    state = address.get('state', '')
    postal_code = address.get('postalCode', '')

    print(f"Resource Type: {resource_type}")
    print(f"Name: {full_name}")
    print(f"Gender: {gender.capitalize()}")
    print(f"Address: {line}, {city}, {state}  {postal_code}")

else:
            print(f"Failed to retrieve data. Status code: {response.status_code}")
