class Game: 
    def __init__(game):
        game.num_of_players = 0
        game.players = []
        game.scores = {}
        game.turn = []

    def set_up(self):
        self.players = []
        for i in range(1,self.num_of_players+1):
            self.players.append(f"Player{i}")
        print(self.players)

game = Game()