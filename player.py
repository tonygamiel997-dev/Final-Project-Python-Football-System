class Player:
    def __init__(self, team, player_id, name, age, position, goals, matches_played):
        """initialize the player with the given attributes"""
        self.team = team
        self.player_id = player_id
        self.name = name
        self.age = age
        self.position = position
        self.goals = goals
        self.matches_played = matches_played

    def display_info(self):
        """display the player's information"""
        print(f"Player ID: {self.player_id}")
        print(f"Team: {self.team}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Position: {self.position}")
        print(f"Goals: {self.goals}")
        print(f"Matches Played: {self.matches_played}")

    def update_info(self,player_id, name, team, age, position, goals, matches_played):
        """update the player's information"""
        self.player_id = player_id
        self.name = name
        self.team = team
        self.age = age
        self.position = position
        self.goals = goals
        self.matches_played = matches_played

    def update_goals(self,goals):
        """update the player's goals"""
        self.goals = goals
    def update_matches(self,matches): 
        """update the number of matches"""   
        self.matches_played = matches





            
  