from motor.motor_asyncio import AsyncIOMotorClient

MONGO_URI = "mongodb://appuser:supersecret123@localhost:27017"
DB_NAME = "shopdb"

client = AsyncIOMotorClient(MONGO_URI)
db = client[DB_NAME]
