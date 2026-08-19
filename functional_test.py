import requests


ENDPOINT = "http://localhost:8000"  # Replace with your actual endpoint


# create item rock
r = requests.post(f"{ENDPOINT}/items", json={"name": "rock"})
assert r.status_code == 200, f"Expected 200, got {r.status_code}"
assert r.json() == {"message": "Added rock to items."}, f"Unexpected response: {r.json()}"

# verify item rock has quantity 0
r = requests.get(f"{ENDPOINT}/items?name=rock")
assert r.status_code == 200, f"Expected 200, got {r.status_code}"
assert r.json() == {"name": "rock", "quantity": 0}, f"Unexpected response: {r.json()}"

# update item rock to have quantity 100
r = requests.put(f"{ENDPOINT}/items", json={"name": "rock", "quantity": 100})
assert r.status_code == 200, f"Expected 200, got {r.status_code}"
assert r.json() == {"message": "Updated rock."}, f"Unexpected response: {r.json()}"

# verify item rock has quantity 100
r = requests.get(f"{ENDPOINT}/items?name=rock")
assert r.status_code == 200, f"Expected 200, got {r.status_code}"
assert r.json() == {"name": "rock", "quantity": 100}, f"Unexpected response: {r.json()}"

# delete item rock
r = requests.delete(f"{ENDPOINT}/items", json={"name": "rock"})
assert r.status_code == 200, f"Expected 200, got {r.status_code}"
assert r.json() == {"message": "Deleted rock."}, f"Unexpected response: {r.json()}"