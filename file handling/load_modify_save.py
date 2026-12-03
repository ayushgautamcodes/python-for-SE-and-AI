import json 

filename = "profile.json"

try:
    with open(filename,"r", encoding = "utf-8") as f:
        data = json.load(f)
except FileNotFoundError:
    print("No file found, Starting with the default data")
    data = {"username": "guest", "level": 1, "skills": [], "active": True}
except json.JSONDecodeError:
    print(f"Error: {filename} is corrupted and can not be read.")
    data = None
if data is not None:
    data["level"] += 1
    data["skills"].append("JSON")

    with open(filename,"w", encoding= "utf-8") as f:
        json.dump(data,f,indent=4)
    print(f"Updated {data['username']} to level {data['level']}.")