"""main program for the system"""
from player import Player
from team import Team
from match import Match
from coach import Coach
from manager import manager
from file_h import save_players, load_players

"""add team, manger and coach"""
team = Team("BSC preussen")
manager = manager("Mirko Joese")
coach = Coach(1, "Paul", 45, 20, " BSC preussen")
coach2 = Coach(2, "Max", 50, 25, " BSC preussen")
manager.add_coach(coach)
manager.add_coach(coach2)

"""add players, matches"""
player1 = Player("BSC PREUSSEN", 1, "Tony", 19, "RW", 4, 4)
player2 = Player("BSC PREUSSEN", 2, "Fatio", 20, "LW", 5, 15)
player3 = Player("BSC PREUSSEN", 3, "Gianni", 21, "CM", 3, 10)
player4 = Player("BSC PREUSSEN", 4, "Noah", 22, "CB", 1, 5)
player5 = Player("BSC PREUSSEN", 5, "Sahin", 23, "GK", 0, 30)

team.add_player(player1)
team.add_player(player2)
team.add_player(player3)
team.add_player(player4)
team.add_player(player5)

match1 = Match(1, "BSC Berlin", "2023-10-15", "Win")
match2 = Match(2, "BSC Hamburg", "2023-11-20", "Loss")
matches = [match1, match2]




def show_menu():
    """menue interface for the system"""
    print("\n===== FOOTBALL CLUB MANAGEMENT SYSTEM =====")
    print("1. Display Players")
    print("2. Add Player")
    print("3. Search Player")
    print("4. Update Player Goals")
    print("5. Display Coaches")
    print("6. Display Matches")
    print("7. Save Players")
    print("8. Exit")


while True:
    #keeping the system until users exits
    show_menu()
    choice = input("Choose an option: ")

    if choice == "1":
        team.display_players()

    elif choice == "2":
        try:
            player_id = int(input("Enter player ID: "))
            name = input("Enter player name: ")
            age = int(input("Enter player age: "))
            position = input("Enter player position: ")
            goals = int(input("Enter player goals: "))
            assists = int(input("Enter player assists: "))
            team.add_player(Player("BSC PREUSSEN", player_id, name, age, position, goals, assists))
            print("Player added successfully.")
        except ValueError:
            print("Invalid input. Please enter valid numbers.")

    elif choice == "3":
        try:
            player_id = int(input("Enter player ID: "))
            team.search_player(player_id)
        except ValueError:
            print("Invalid input. Please enter a valid player ID.")

    elif choice == "4":
        try:
            player_id = int(input("Enter player ID: "))
            player = team.search_player(player_id)
            if player:
                goals = int(input("Enter new goals: "))
                player.update_goals(goals)
                print("Goals updated!")
        except ValueError:
            print("Invalid input. Please enter valid numbers.")

    elif choice == "5":
        manager.display_coaches()

    elif choice == "6":
        for match in matches:
            match.display_info()

    elif choice == "7":
        save_players(team.players)

    elif choice == "8":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")


