class Team:
    def __init__(self,team_name):
        """Initialize a Team object with a team name and an empty list of players."""
        self.team_name = team_name
        self.players = []

    def add_player(self, player):
        """Add a Player object to the team's list of players."""
        self.players.append(player)
        print(f"Player {player.name} added to team {self.team_name}.")
    
    def display_players(self):
        """Display information for all players in the team."""
        print(f"Players in team {self.team_name}:")
        # Loop through the list of players and call their display_info
        for player in self.players:
            player.display_info() 


    def search_player(self, player_id):
        """Search for a player by their ID and display their information if found."""
        for player in self.players:
            if player.player_id == player_id:
                print(f"Player found: {player.name}, ID: {player.player_id}, Team: {player.team}, Age: {player.age}, Position: {player.position}, Goals: {player.goals}, Matches Played: {player.matches_played}")
                return player
        print(f"No player found with ID: {player_id}")
        return None

    