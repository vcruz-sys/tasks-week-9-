#Use the template below to get started

url = https://api.nationalize.io/name=nathaniel
response = requests.get(l)

if response.status_code == "ok":
    data = response.json()
else:
    print(f"Error code: {"this is not working"}")
name = data[index of name]
print(name)