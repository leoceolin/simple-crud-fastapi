def playerEntity(db_item) -> dict:
    return {
        "id": str(db_item['_id']),
        "name": db_item['player_name'],
        "age": db_item['player_age'],
        "team": db_item['player_team']
    }

def listPlayersEntity(db_item_list) -> list:
    list_players = []
    for item in db_item_list:
        list_players.append(playerEntity(item))
    return list_players