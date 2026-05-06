from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["mydatabase"]
collection = db["mycollection"]

document = {"name": "Apurv", "age": 22, "city": "Ahmedabad"}
insert_result = collection.insert_one(document)

print(f"Inserted document ID: {insert_result.inserted_id}")