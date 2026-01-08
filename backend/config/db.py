from pymongo import MongoClient
import os

client = MongoClient("mongodb://localhost:27017/")
db = client["ChessAIDB"]

users = db.users
games = db.games
moves = db.moves