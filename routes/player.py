from fastapi import APIRouter
from config.database import connection
from models.player import Player
from schemas.player import playerEntity, listPlayersEntity
from bson import ObjectId

player_router = APIRouter()

@player_router.get('/')
async def home():
    return "Welcome to FullStack Farm"

# list all players
@player_router.get('/players')
async def list_players():
    return listPlayersEntity(connection.local.player.find())

# details of a player
@player_router.get('/players/{player_id}')
def get_player_by_id(player_id):
    return playerEntity(
        connection.local.player.find_one
        (
            {"_id": ObjectId(player_id)}
        )
    )

# insert new players
@player_router.post('/players')
async def insert_player(player: Player):
    connection.local.player.insert_one(dict(player))
    return listPlayersEntity(connection.local.player.find())

# update player
@player_router.put('/players/{player_id}')
async def update_player(player_id, player: Player):
    connection.local.player.find_one_and_update(
        {
            "_id": ObjectId(player_id)
        },
        {
            "$set": dict(player)
        }
    )
    return playerEntity(
        connection.local.player.find_one(
            {
            "_id": ObjectId(player_id)
            } 
        )
    )

# delete player
@player_router.delete('/players/{player_id}')
async def delete_player(player_id):
    return playerEntity(
        connection.local.player.find_one_and_delete(
            {
                "_id": ObjectId(player_id)
            }
        )
    )