class Player:
    def __init__(self, name):
        self.name = name
        self.penalties = 0
        self.escape_time = 0.0

    def add_penalty(self):
        self.penalties += 10
