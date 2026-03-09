#Task-1: Build a JSON structure
import json

user_profile = {
    "name": "John Doe",
    "age": 30,
    "email": "john.doe@example.com",
    "is_active": True,
    "skills": ["Python", "JavaScript", "SQL"]
}

user_profile_json = json.dumps(user_profile, indent=4)
print(user_profile_json)

#Task 2 — Parse an API Response

api_response = """{"status": "success", "data": {"user_id": 101, "username": "alex99", "score": 87.5}}"""

parsed_response = json.loads(api_response)

print("The ",parsed_response['data']['username'])
print("The ",parsed_response['data']['score'])
print(f"A message: User {parsed_response['data']['username']} scored {parsed_response['data']['score']} points\n")

#Task 3 — Handle Nested JSON

json_data = """{
  "name": "Priya",
  "address": {
    "city": "Bengaluru",
    "state": "Karnataka",
    "zip": "560001"
  }
}
"""
json_object = json.loads(json_data)

print("City:", json_object['address']['city'])
print("ZIP:", json_object['address']['zip'])

json_object['address']['country'] = "India"

json_data = json.dumps(json_object, indent=4)
print(json_data)