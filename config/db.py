from pymongo import MongoClient

# 🔹 Replace YOUR_PASSWORD with your actual Atlas password
MONGO_URI = "mongodb://localhost:27017/"

client = MongoClient(MONGO_URI)

db = client["trip_planner"]

users_collection = db["users"]
history_collection = db["trip_history"]
