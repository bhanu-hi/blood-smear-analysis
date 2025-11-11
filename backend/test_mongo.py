from pymongo import MongoClient
import os
from dotenv import load_dotenv

# Load environment variables
env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
load_dotenv(env_path)

MONGO_URI = os.getenv('MONGO_URI')
print(f"Testing connection to: {MONGO_URI[:50]}...")

try:
    # Try with longer timeout
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=30000)
    client.admin.command('ping')
    print("✓ Successfully connected to MongoDB Atlas!")
    
    # List databases
    dbs = client.list_database_names()
    print(f"Available databases: {dbs}")
    
    # Check bloodsmear database
    db = client['bloodsmear']
    collections = db.list_collection_names()
    print(f"Collections in bloodsmear: {collections}")
    
except Exception as e:
    print(f"✗ Connection failed: {type(e).__name__}")
    print(f"Error details: {e}")
