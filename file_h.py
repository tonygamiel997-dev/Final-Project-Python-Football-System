from player import Player

def save_players(players):
    #open the file in write mode and save player data
    try:
        with open("players.txt", "w") as file:
            for player in players:
                file.write(
                    f"{player.player_id},{player.name},"
                    f"{player.age},{player.position},"
                    f"{player.goals},{player.matches_played}\n"
                )

        print("Players saved !")

    except Exception as error:
        print("Error saving players:", error) 


def load_players():
    players = []
    try:
        with open("players.txt", "r") as file:
         for line in file:
            player_data = line.strip().split(",")
        if len(player_data) == 6:
         player_id, name, age, position, goals, matches_played = player_data
         players.append(
         Player(
        "BSC PREUSSEN",
         int(player_id),
        name,
        int(age),
        position,
        int(goals),
        int(matches_played),
        )
                    )
    except FileNotFoundError:
        print("No saved players found.")
    except Exception as error:
        print("Error loading players:", error)

    return players