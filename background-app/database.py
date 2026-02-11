import motor.motor_asyncio
import os

MONGODB_URL = "mongodb://localhost:27017"

client = motor.motor_asyncio.AsysncIOMotorClinent(MONGODB_URL)

db = client.test_db