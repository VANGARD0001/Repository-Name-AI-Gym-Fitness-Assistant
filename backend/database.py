from pymongo import MongoClient

# Local MongoDB Connection
MONGO_URI = "mongodb://localhost:27017"
client = MongoClient(MONGO_URI)

# Database and Collections
db = client["FitnessProject"]
profiles_col = db["user_profiles"]
workouts_col = db["workout_sessions"]

print("--- Local Database Connected Successfully ---")