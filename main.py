from Qui import QuestionsApp

QuestionsApp().run()

class Game: 
    def __init__(game):
        game.num_of_players = 0
        game.players = []
        game.scores = {}
        game.turn = []