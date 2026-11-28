class Coach:
    def __init__(self, coach_id, name, age, experience, team):
        """Initialize a Coach object with the given details."""
        self.coach_id = coach_id
        self.name = name
        self.age = age
        self.experience = experience
        self.team = team

    def display_info(self):
        """Display the coach's information."""
        print(f"Coach ID: {self.coach_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Experience: {self.experience} years")
        print(f"Team: {self.team}")

    def update_info(self, name, age):
        """Update the coach's name and age."""
        self.name = name
        self.age = age

    def update_experience(self, experience):
        """Update the coach's experience."""
        self.experience = experience

    def update_team(self, team):
        """Update the coach's team."""
        self.team = team


