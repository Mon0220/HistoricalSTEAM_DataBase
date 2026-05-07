from flask import Flask, jsonify, request
from pymongo import MongoClient

app = Flask(__name__)

client = MongoClient("mongodb://localhost:27017/")
db = client["historical_stem_nosql"]

scientists = db["scientists"]
events = db["events"]

@app.route("/", methods=["GET"])
def home():
    return "MongoDB NoSQL API is running!", 200


# Query 1: Scientists born in France
@app.route("/query1/france", methods=["GET"])
def query1_france():
    result = list(scientists.find({"country": "France"}, {"_id": 0}))
    return jsonify(result)


# Query 2: Scientists who contributed to Computing
@app.route("/query2/computing", methods=["GET"])
def query2_computing():
    result = list(scientists.find({"fields": "Computing"}, {"_id": 0}))
    return jsonify(result)


# Query 3: Scientists who contributed to more than one field
@app.route("/query3/multiple-fields", methods=["GET"])
def query3_multiple_fields():
    result = list(scientists.find(
        {"fields.1": {"$exists": True}},
        {"_id": 0}
    ))
    return jsonify(result)


# Query 4: Update Mary Jackson death year to 2005
@app.route("/query4/update-mary-jackson", methods=["PUT"])
def query4_update_mary():
    scientists.update_one(
        {"name": "Mary Jackson"},
        {"$set": {"deathYear": 2005}}
    )
    result = scientists.find_one({"name": "Mary Jackson"}, {"_id": 0})
    return jsonify(result)



# Query 13: Add a new scientist
@app.route("/query13/add-scientist", methods=["POST"])
def query13_add_scientist():
    new_scientist = {
        "name": "Katherine Johnson",
        "birthYear": 1918,
        "deathYear": 2020,
        "country": "USA",
        "fields": ["Mathematics", "Space Science"],
        "organisations": ["NASA"],
        "workedWith": []
    }

    scientists.insert_one(new_scientist)
    new_scientist.pop("_id", None)

    return jsonify({
        "message": "Scientist added successfully",
        "scientist": new_scientist
    }), 201


# Query 4: Update Mary Jackson death year
@app.route('/query4/update-mary-jackson', methods=['PUT'])
def query4_update_mary_jackson():

    scientists.update_one(
        {"name": "Mary Jackson"},
        {"$set": {"deathYear": 2005}}
    )

    result = scientists.find_one(
        {"name": "Mary Jackson"},
        {"_id": 0}
    )

    return jsonify(result)

  # Query 5: Scientists who died before 40
@app.route('/query5/died-before-40', methods=['GET'])
def query5_died_before_40():

    result = list(scientists.find(
        {
            "deathYear": {"$ne": None},
            "$expr": {
                "$lt": [
                    {"$subtract": ["$deathYear", "$birthYear"]},
                    40
                ]
            }
        },
        {"_id": 0}
    ))

    return jsonify(result)

    # Query 6: Countries with most scientists
@app.route('/query6/countries-most-scientists', methods=['GET'])
def query6_countries_most_scientists():

    result = list(scientists.aggregate([
        {
            "$group": {
                "_id": "$country",
                "numberOfScientists": {"$sum": 1}
            }
        },
        {
            "$sort": {"numberOfScientists": -1}
        },
        {
            "$project": {
                "_id": 0,
                "country": "$_id",
                "numberOfScientists": 1
            }
        }
    ]))

    return jsonify(result)

    
# Query 7: Scientists still alive
@app.route("/query7/still-alive", methods=["GET"])
def query7_still_alive():
    result = list(scientists.find({"deathYear": None}, {"_id": 0}))
    return jsonify(result)

# Query 8: Scientists who worked for NASA
@app.route('/query8/nasa-scientists', methods=['GET'])
def query8_nasa_scientists():

    result = list(scientists.find(
        {"organisations": "NASA"},
        {"_id": 0}
    ))

    return jsonify(result)

    # Query 9: Scientists who worked with Einstein
@app.route('/query9/worked-with-einstein', methods=['GET'])
def query9_worked_with_einstein():

    result = list(scientists.find(
        {"workedWith": "Albert Einstein"},
        {"_id": 0}
    ))

    return jsonify(result)

    # Query 10: Countries with most research field contributions
@app.route('/query10/countries-most-fields', methods=['GET'])
def query10_countries_most_fields():

    result = list(scientists.aggregate([
        {"$unwind": "$fields"},
        {
            "$group": {
                "_id": "$country",
                "numberOfFields": {"$sum": 1}
            }
        },
        {
            "$sort": {"numberOfFields": -1}
        },
        {
            "$project": {
                "_id": 0,
                "country": "$_id",
                "numberOfFields": 1
            }
        }
    ]))

    return jsonify(result)


# Query 11: Show created event
@app.route('/query11/show-events', methods=['GET'])
def query11_show_events():

    result = list(events.find({}, {"_id": 0}))

    return jsonify(result)


# Query 12: Update event date
@app.route('/query12/update-event-date', methods=['PUT'])
def query12_update_event_date():

    events.update_one(
        {"eventTitle": "Women in STEM Conference"},
        {"$set": {"eventDate": "2026-09-01"}}
    )

    result = events.find_one(
        {"eventTitle": "Women in STEM Conference"},
        {"_id": 0}
    )

    return jsonify(result)
    
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)