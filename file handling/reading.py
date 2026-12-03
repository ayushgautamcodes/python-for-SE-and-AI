import json

user_profile ={
    "username": "ayush_dev",
    "level": 3,
    "skills": ["Python","file I/O"],
    "active": True
}

with open ("profile.json", "w", encoding="utf-8") as f:
    json.dump(user_profile,f,indent=4)