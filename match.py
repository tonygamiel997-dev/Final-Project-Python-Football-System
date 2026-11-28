class Match:
    def __init__(self, match_id, opponent, date, result):
        """Initialize a Match object with match ID, opponent, date, and result."""
        self.match_id = match_id
        self.opponent = opponent
        self.date = date
        self.result = result

    def display_info(self):
        """Display the match information."""
        print(f"Match ID: {self.match_id}")
        print(f"Opponent: {self.opponent}")
        print(f"Date: {self.date}")
        print(f"Result: {self.result}")

    def update_result(self, new_result):
        """Update the result of the match."""
        self.result = new_result

    def update_date(self, new_date):
        """Update the date of the match."""
        self.date = new_date

    def update_opponent(self, new_opponent):
        """Update the opponent of the match."""
        self.opponent = new_opponent
        

