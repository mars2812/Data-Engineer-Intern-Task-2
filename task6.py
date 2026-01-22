'''Task 6: Implement a class Team with len so that len(team) returns the number of players.'''
class Team:
    def __init__(self, players):
        self.players = players
    
    def __len__(self):
        return len(self.players)

team = Team(["John", "Jane", "Bob"])
team1 = Team(["Milan", "Rajan", "Umesh", "hemant", "Prakash"])
print(len(team))  
print(len(team1))