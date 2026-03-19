def assign_achievements(player_list):
    if len(player_list) == 0:
        return player_list

    highest_score = player_list[0]["efficiency"]
    for player in player_list:
        if player["efficiency"] > highest_score:
            highest_score = player["efficiency"]

    for player in player_list:
        achievements = set()

        damage_dealt = 0
        damage_received = 0

        for action in player["actions"]:
            if action > 0:
                damage_dealt = damage_dealt + action
            elif action < 0:
                damage_received = damage_received + (action * -1)

        if damage_dealt > 50:
            achievements.add("Berserker")
        if damage_received > 20:
            achievements.add("Tank")
        if damage_received == 0:
            achievements.add("Lucky")
        if player["efficiency"] == highest_score:
            achievements.add("MVP")

        player["achievements"] = achievements

    return player_list
