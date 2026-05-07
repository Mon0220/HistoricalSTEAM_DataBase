from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["historical_stem_nosql"]

scientists = db["scientists"]
events = db["events"]

# Clear old data to avoid duplicates
scientists.delete_many({})
events.delete_many({})

# Insert scientists as NoSQL documents
scientists.insert_many([
    {
        "name": "Ada Lovelace",
        "birthYear": 1815,
        "deathYear": 1852,
        "country": "Britain",
        "fields": ["Mathematics", "Computing"],
        "organisations": [],
        "workedWith": []
    },
    {
        "name": "Rosalind Franklin",
        "birthYear": 1920,
        "deathYear": 1958,
        "country": "Britain",
        "fields": ["Biology", "Physics"],
        "organisations": [],
        "workedWith": []
    },
    {
        "name": "Emilie du Chatelet",
        "birthYear": 1706,
        "deathYear": 1749,
        "country": "France",
        "fields": ["Mathematics", "Physics"],
        "organisations": [],
        "workedWith": []
    },
    {
        "name": "Sophie Germain",
        "birthYear": 1776,
        "deathYear": 1831,
        "country": "France",
        "fields": ["Mathematics"],
        "organisations": [],
        "workedWith": []
    },
    {
        "name": "Yvonne Choquet-Bruhat",
        "birthYear": 1923,
        "deathYear": None,
        "country": "France",
        "fields": ["Mathematics", "Physics"],
        "organisations": [],
        "workedWith": []
    },
    {
        "name": "Emmy Noether",
        "birthYear": 1882,
        "deathYear": 1935,
        "country": "Germany",
        "fields": ["Mathematics", "Physics"],
        "organisations": ["University of Gottingen"],
        "workedWith": ["Albert Einstein"]
    },
    {
        "name": "Fumiko Yonezawa",
        "birthYear": 1938,
        "deathYear": 2019,
        "country": "Japan",
        "fields": ["Physics", "Computing"],
        "organisations": [],
        "workedWith": []
    },
    {
        "name": "Marie Curie",
        "birthYear": 1867,
        "deathYear": 1934,
        "country": "Poland",
        "fields": ["Physics", "Chemistry"],
        "organisations": [],
        "workedWith": []
    },
    {
        "name": "Grace Hopper",
        "birthYear": 1906,
        "deathYear": 1992,
        "country": "USA",
        "fields": ["Computing", "Engineering"],
        "organisations": ["United States Navy"],
        "workedWith": []
    },
    {
        "name": "Mary Jackson",
        "birthYear": 1921,
        "deathYear": 1944,
        "country": "USA",
        "fields": ["Engineering", "Mathematics"],
        "organisations": ["NASA"],
        "workedWith": []
    }
])

# Insert event data as NoSQL documents
events.insert_one({
    "eventTitle": "Women in STEM Conference",
    "eventDate": "2026-08-15",
    "room": {
        "roomName": "Newton Lecture Hall",
        "roomType": "Lecture Room",
        "capacity": 120
    },
    "requiresTicket": True,
    "speakers": ["Dr Amelia Brown"],
    "scientists": ["Marie Curie"]
})

print("MongoDB NoSQL database created successfully!")