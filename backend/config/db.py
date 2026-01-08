from pymongo import MongoClient
import os

client = MongoClient(os.getenv("mongodb+srv://RaghavaB:ragaev@1205@cluster0.wkajtjb.mongodb.net/?appName=Cluster0", "mongodb://localhost:27017"))
db = client["chess_ai_db"]

users = db.users
games = db.games
moves = db.moves