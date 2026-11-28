class manager:
    def __init__(self, name):
        """Initialize a manager object with the given name."""
        self.name = name
        self.teams = []
        self.coaches = []

    def add_team(self, team):
        """Add a football team to the manager's list of teams."""
        self.teams.append(team)
        print(f"Team {team.team_name} added to manager {self.name}'s list.")    
    
    def display_teams(self):
        """Display the names of all football teams managed by the manager."""
        print("football teams:")
        #Display the names of all teams managed by the manager
        for team in self.teams:
            print(team.team_name)
            

    def add_coach(self, coach):
        """Add a coach to the manager's list of coaches."""
        self.coaches.append(coach)
        
    def display_coaches(self):
        """Display the names of all coaches managed by the manager."""
        print("Coaches:")
        
        for coach in self.coaches:
            coach.display_info()    
